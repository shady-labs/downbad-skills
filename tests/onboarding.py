"""Rehearse the published CLI against disposable, loopback-only workspace state."""
import json
import os
import secrets
import subprocess
import sys
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

binary = Path(sys.argv[1]).resolve()
token = "dbk_" + secrets.token_urlsafe(32)
homepage = "11111111-2222-4333-8444-555555555555"
items = [{"id": homepage, "freshness": "fresh",
          "name": "Homepage", "target": "https://www.example.org/", "type": "http"}]
access = "read"
requests = []
create = [("POST", "/v1/monitors")]


def require(condition, message):
    if not condition:
        raise SystemExit(message)


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, code, obj):
        self.send_response(code)
        self.end_headers()
        self.wfile.write(json.dumps(obj).encode())

    def handle_api(self):
        requests.append((self.command, self.path))
        if access == "revoked" or self.headers.get("Authorization") != "Bearer " + token:
            return self.reply(401, {})
        if self.path == "/v1/workspace" and self.command == "GET":
            return self.reply(200, {"slug": "example"})
        if self.path != "/v1/monitors":
            return self.reply(404, {})
        if self.command == "GET":
            return self.reply(200, {"items": items})
        if self.command != "POST":
            return self.reply(405, {})
        if access != "approved":
            return self.reply(403, {})
        monitor = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if monitor.get("target") != "https://api.example.org/health" or monitor.get("published") is not False:
            return self.reply(400, {})
        items.append(dict(monitor, status="up", checkedAt=time.time_ns() // 1000000))
        self.reply(201, items[-1])

    do_GET = do_POST = do_PATCH = do_PUT = do_DELETE = handle_api


with HTTPServer(("127.0.0.1", 0), Handler) as server, tempfile.TemporaryDirectory() as d:
    threading.Thread(target=server.serve_forever, daemon=True).start()
    env = dict(PATH=os.environ["PATH"], HOME=d, XDG_CONFIG_HOME=d, DOWNBAD_TOKEN=token, DOWNBAD_URL=f"http://127.0.0.1:{server.server_port}")
    config = Path(d, "downbad.yaml")
    config.write_text("""version: 1
workspace: example
monitors:
  - name: API health
    url: https://api.example.org/health
    published: false
    interval: 120s
""")

    recipient = "oncall@example.invalid"

    def run(*args, denied=None, writes=(), local=False):
        before = len(requests)
        p = subprocess.run([binary, *args, "--json"], cwd=d, env=env,
                           capture_output=True, text=True, timeout=10)
        phase = f"{access} {' '.join(args)}"
        require(all(secret not in p.stderr + p.stdout for secret in (token, recipient)),
                f"{phase} exposed private input")
        calls = requests[before:]
        require(not local or not calls, f"{phase} must be offline")
        require([call for call in calls if call[0] != "GET"] == list(writes),
                f"{phase} expected {len(writes)} monitor creates and no other writes")
        if denied is not None:
            require(p.returncode > 0 and str(denied) in p.stderr, f"{phase} expected rejection {denied}")
            return
        require(p.returncode == 0, f"{phase} failed with exit {p.returncode}")
        return json.loads(p.stdout)

    monitor_only = config.read_text()
    config.write_text(monitor_only + f"""alerts:
  - name: Test recipient
    event: infrastructure
    email: {recipient}
""")
    run("apply", "--yes", denied="known fields", local=True)
    config.write_text(monitor_only)
    run("validate", local=True)
    plan = run("plan")
    require(len(plan["changes"]) == 1, "Expected one new monitor")
    require(plan["changes"][0]["settings"]["published"] is False, "Expected a private monitor")
    run("apply", "--yes", denied=403, writes=create)
    require(len(items) == 1, "Read-only apply changed the workspace")

    access = "approved"
    config.write_text(monitor_only.replace("name: API health", f"name: Homepage\n    id: {homepage}"))
    replacement = run("plan")["changes"][0]["settings"]
    require(replacement["confirmed"] is False and "checks" in replacement["impact"]
            and "server links" in replacement["impact"], "Missing target replacement warning")
    run("apply", "--yes", denied="replace_from")

    config.write_text(monitor_only)
    require(plan == run("apply", "--dry-run"), "Dry run diverged from the approved plan")
    start = time.time_ns() // 1000000
    run("apply", "--yes", writes=create)
    require(run("monitors", "list")["items"][-1]["checkedAt"] >= start, "Missing fresh check")
    require(run("plan")["changes"] == [], "Repeat plan proposed a change")
    require(run("apply", "--yes")["changes"] == [], "Repeat apply proposed a change")
    access = "revoked"
    run("status", denied=401)
    run("monitors", "create", "https://api.example.org/health", denied=401, writes=create)
    require(len(items) == 2, "Expected exactly one accepted create")
    server.shutdown()
    print("Email rejected offline, replacement blocked, one private check, no repeat write, access revoked")

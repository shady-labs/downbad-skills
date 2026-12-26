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
items = [{"name": "Homepage", "target": "https://www.example.org/", "type": "http"}]
access = "read"
requests = []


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
        if access != "approved":
            return self.reply(403, {})
        monitor = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        assert monitor["target"] == "https://api.example.org/health"
        items.append(dict(monitor, status="up", checkedAt=time.time_ns() // 1000000))
        self.reply(201, items[-1])

    do_GET = do_POST = handle_api


with HTTPServer(("127.0.0.1", 0), Handler) as server, tempfile.TemporaryDirectory() as d:
    threading.Thread(target=server.serve_forever, daemon=True).start()
    env = dict(os.environ, DOWNBAD_TOKEN=token, DOWNBAD_URL=f"http://127.0.0.1:{server.server_port}")
    config = Path(d, "downbad.yaml")
    config.write_text("""version: 1
workspace: example
monitors:
  - name: API health
    url: https://api.example.org/health
    published: false
    interval: 120s
""")

    def run(*args, denied=None):
        p = subprocess.run([binary, *args, "--json"], cwd=d, env=env,
                           capture_output=True, text=True, timeout=10)
        assert token not in p.stderr + p.stdout
        if denied:
            assert p.returncode and str(denied) in p.stderr
            return
        assert not p.returncode, p.stderr
        return json.loads(p.stdout)

    # Email recipients belong to the dashboard. An unsupported address in
    # a plan must fail locally, even before applying its valid monitor.
    monitor_only = config.read_text()
    recipient = "oncall@example.invalid"
    config.write_text(monitor_only + f"""alerts:
  - name: Test recipient
    event: infrastructure
    email: {recipient}
""")
    invalid = subprocess.run([binary, "apply", "--yes", "--json"], cwd=d, env=env,
                             capture_output=True, text=True, timeout=10)
    assert invalid.returncode and not requests
    for private in (recipient, token):
        assert private not in invalid.stdout + invalid.stderr

    config.write_text(monitor_only)
    run("validate")
    plan = run("plan")
    assert len(plan["changes"]) == 1 and len(items) == 1
    assert plan["changes"][0]["settings"]["published"] is False
    run("apply", "--yes", denied=403)
    access = "approved"
    assert plan == run("apply", "--dry-run")
    start = time.time_ns() // 1000000
    run("apply", "--yes")
    assert run("monitors", "list")["items"][-1]["checkedAt"] >= start
    assert run("plan")["changes"] == run("apply", "--yes")["changes"] == []
    access = "revoked"
    run("status", denied=401)
    run("monitors", "create", "https://api.example.org/health", denied=401)
    assert len(items) == 2
    assert all(method == "GET" or (method, path) == ("POST", "/v1/monitors")
               for method, path in requests)
    server.shutdown()
    print("Unsupported email rule rejected locally, one fresh check, no duplicate, revoked reads and writes denied")

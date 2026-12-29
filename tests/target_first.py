"""Keep ordinary host onboarding ahead of the opt-in probe guide."""
from pathlib import Path

guide = (Path(__file__).resolve().parents[1] / 'skills/downbad-setup/SKILL.md').read_text()
general, pilot = guide.split('### Delhi checks and community probes')
assert general.index('### Find the target') < general.index('### Remote server') < general.index('### Verify the outcome')
for cue in ['Pairing confirms identity', 'timestamped reading', 'pninefive Agent', 'DownBadAgent', 'existing records']:
    assert cue in general, cue
assert 'volunteer request' in pilot and '24-hour' in pilot

import sys
from pathlib import Path
import yaml

data = yaml.safe_load(Path('.github/workflows/ci.yml').read_text())
assert data.get('permissions') == {'contents': 'read'}
on = data.get('on', data.get(True))
assert 'pull_request_target' not in on
jobs = data['jobs']
assert jobs['test'].get('continue-on-error') is not True
assert jobs['informational-lint'].get('continue-on-error') is True
print('clean workflow ok')
sys.exit(0)

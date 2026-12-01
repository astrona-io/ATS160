# The lab's own checks. check.py runs this file with wants(), load_yaml(),
# load_json(), exists(), read() and command() defined.
PROBE = {
    'name': 'probe', 'version': '3.1', 'debug': False, 'port': 9090, 'owner': None,
    'engine': {'type': 'ion', 'thrust': 0.75},
    'sensors': ['camera', 'magnetometer'],
    'stations': [{'name': 'outpost', 'channel': 4}, {'name': 'starfleet', 'channel': 9}],
}
RELAY = {
    'name': 'relay', 'enabled': True, 'retries': 3, 'targets': ['outpost', 'bridge'],
    'limits': {'cpu': '500m', 'memory': '256Mi'},
}


def same(left, right):
    """Equal data, where true is not 1 and 3 is not 3.0."""
    if isinstance(left, dict) and isinstance(right, dict):
        return left.keys() == right.keys() and all(same(left[key], right[key]) for key in left)
    if isinstance(left, list) and isinstance(right, list):
        return len(left) == len(right) and all(same(a, b) for a, b in zip(left, right))
    return type(left) is type(right) and left == right


if wants('probe-json'):
    data = load_json(WORKSPACE + '/probe.json')
    assert same(data, PROBE), 'probe.json does not hold the same data as probe.yaml'

if wants('relay-yaml'):
    text = read(WORKSPACE + '/relay.yaml')
    data = load_yaml(WORKSPACE + '/relay.yaml')
    assert same(data, RELAY), 'relay.yaml does not hold the same data as relay.json'
    assert not any(mark in text for mark in '{}[]'), 'relay.yaml uses JSON braces or brackets; write it in block style'

if wants('sources-kept'):
    for name in ('probe.json', 'relay.yaml'):
        assert exists(WORKSPACE + '/' + name), 'Missing ' + name
    sums = str(DIRECTORY / 'sources.sha256')
    result = command(['sudo', 'sh', '-c', 'cd "$1" && sha256sum -c --quiet "$2"', 'sh', WORKSPACE, sums], success=False)
    assert result.returncode == 0, 'probe.yaml or relay.json changed; keep the source files as they are'

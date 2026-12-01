# Convert Configuration Between YAML And JSON

The folder `~/probe-160-010-02-01` holds two configuration files: `probe.yaml`, the settings of the probe service in YAML, and `relay.json`, the settings of the relay service in JSON. A new monitoring tool reads only JSON, and the relay team wants its file as readable YAML.

1. Create `probe.json` in the same folder: valid JSON that holds the same data as `probe.yaml`, with the same types.
2. Create `relay.yaml` in the same folder: valid YAML in block style (no curly or square brackets) that holds the same data as `relay.json`.
3. Keep `probe.yaml` and `relay.json` exactly as they are.

You are done when `astrona submit --watch` shows every check passing. Do not edit or rename the two source files.

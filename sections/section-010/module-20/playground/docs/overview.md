# Guided Practice: Four Configuration Formats

This is a playground, not a lab. Nothing is graded. Use it to follow the commands on the module pages.

## Starting state

The virtual machine runs Ubuntu 24.04 with `jq` 1.8.2, `yq` 4.54.3 and Python 3.12. You are logged in as the user `student`. Your home folder holds one folder, `probe`, with these files:

- `probe.yaml`, the probe settings in YAML block style;
- `probe.toml` and `probe.ini`, the same settings in TOML and in INI;
- `relay.json`, the relay settings as JSON;
- `flow.yaml`, a YAML file in flow style;
- `notes.json`, a JSON file with a comment, which JSON does not allow.

The terminal starts in another folder, so move into `probe` first:

```sh
cd ~/probe
```

## Things to try

1. Run `jq . relay.json` and `jq . notes.json`, and read the error for the comment.
2. Print the type of a value with `yq '.version | tag' probe.yaml`, then remove the quotes around the version in `nano` and ask again.
3. Turn `flow.yaml` into block style with `yq -P flow.yaml`.
4. Convert `probe.yaml` to JSON and back with `yq -o json` and `yq -p json -o yaml`, and compare the result with `diff`.
5. Read `probe.toml` with `tomllib` and `probe.ini` with `configparser` in Python, and compare the types.

## Clean up

Nothing here touches anything outside the `probe` folder. To start over, end the playground and start it again. The playground is removed when you finish the module.

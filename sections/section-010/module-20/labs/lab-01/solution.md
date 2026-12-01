# Convert Configuration Between YAML And JSON — Solution

You solve this lab with two `yq` commands. Keep `astrona submit --watch` running in a second terminal: it grades the lab again and again while you work and records nothing. Each check passes as you finish its task.

## Step 1: look at the starting state

The terminal starts in another folder. Move into the lab folder and list it:

```sh
cd ~/probe-160-010-02-01
ls
```

```text
probe.yaml  relay.json
```

Print the YAML file:

```sh
cat probe.yaml
```

```text
# Telemetry settings for the probe
name: probe
version: "3.1"
debug: false
port: 9090
owner: null
engine:
  type: ion
  thrust: 0.75
sensors:
  - camera
  - magnetometer
stations:
  - name: outpost
    channel: 4
  - name: starfleet
    channel: 9
```

The version is in quotes, so it is a string. The port is a number, `debug` is a boolean and `owner` is null. The JSON file must keep all of these types. Now print the JSON file:

```sh
cat relay.json
```

```text
{"name": "relay", "enabled": true, "retries": 3, "targets": ["outpost", "bridge"], "limits": {"cpu": "500m", "memory": "256Mi"}}
```

## Step 2: convert probe.yaml to JSON (check `probe-json`)

`yq -o json` reads the YAML file and prints the same data as JSON. The `>` sign writes that output to a new file:

```sh
yq -o json probe.yaml > probe.json
```

The command prints nothing. Check the new file with `jq`, which accepts only valid JSON:

```sh
jq . probe.json
```

```text
{
  "name": "probe",
  "version": "3.1",
  "debug": false,
  "port": 9090,
  "owner": null,
  "engine": {
    "type": "ion",
    "thrust": 0.75
  },
  "sensors": [
    "camera",
    "magnetometer"
  ],
  "stations": [
    {
      "name": "outpost",
      "channel": 4
    },
    {
      "name": "starfleet",
      "channel": 9
    }
  ]
}
```

`"3.1"` kept its quotes, so it is still a string, and `9090` is still a number. The comment from the YAML file is gone, because JSON has no comments. That is expected.

## Step 3: convert relay.json to YAML (check `relay-yaml`)

For the other direction, `-p json` names the input format and `-o yaml` the output format:

```sh
yq -p json -o yaml relay.json > relay.yaml
```

Print the result:

```sh
cat relay.yaml
```

```text
name: relay
enabled: true
retries: 3
targets:
  - outpost
  - bridge
limits:
  cpu: 500m
  memory: 256Mi
```

The file is in block style: one pair per line, `- ` for list items, and no brackets. Read one value back to check that `yq` accepts the file:

```sh
yq .limits.memory relay.yaml
```

```text
256Mi
```

## Step 4: check the source files (check `sources-kept`)

Both commands only read `probe.yaml` and `relay.json` and wrote new files, so the sources are unchanged. List the folder to see all four files:

```sh
ls
```

```text
probe.json  probe.yaml  relay.json  relay.yaml
```

## Step 5: submit

When `astrona submit --watch` shows every check passing, stop it with Ctrl+C and run `astrona submit`. This grades the lab for real, ends the attempt and removes the lab.

To undo the work at any time, remove the two new files with `rm probe.json relay.yaml` and run the commands again.

## Common pitfalls

> [!WARNING]
> - `yq relay.json > relay.yaml` without `-o yaml` writes JSON into `relay.yaml`, because `yq` keeps the output format of a `.json` file. The `relay-yaml` check then finds brackets.
> - `yq -o json probe.yaml > probe.yaml` empties the source file before `yq` reads it. Always write to a new file name.
> - Writing the JSON by hand is slow and easy to get wrong: a missing quote around `"3.1"` turns the version into a number, and the `probe-json` check compares types too.

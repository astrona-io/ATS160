# Convert Between YAML And JSON

You will often have data in one format and need it in the other. A web service answers in JSON, and you want to keep the answer as a readable YAML file. Or a tool reads only JSON, and your settings are in YAML. Because YAML and JSON hold the same kind of tree, a tool can convert one into the other without losing any data.

This page converts the probe settings from YAML to JSON and the relay settings from JSON to YAML with `yq`, and shows what a conversion keeps and what it loses.

## Input format and output format

`yq` reads a file in one format, builds the tree, and prints the tree in another format. Two options choose the formats:

- `-p` (long form `--input-format`) names the format of the file `yq` reads.
- `-o` (long form `--output-format`) names the format `yq` prints.

The picture shows the two directions this page uses.

![Diagram: yq -o json turns probe.yaml into JSON, and yq -p json -o yaml turns relay.json into YAML](images/convert.svg)

`yq` also guesses the input format from the file extension, but naming both formats makes a command clear to anyone who reads it later.

## From YAML to JSON

Move into the `probe` folder and print the probe settings as JSON:

```sh
cd ~/probe
yq -o json probe.yaml
```

```text
{
  "name": "probe",
  "version": "2.4",
  "debug": false,
  "port": 8080,
  "owner": null,
  "engine": {
    "type": "ion",
    "thrust": 0.5
  },
  "sensors": [
    "camera",
    "spectrometer"
  ],
  "stations": [
    {
      "name": "outpost",
      "channel": 7
    },
    {
      "name": "bridge",
      "channel": 12
    }
  ]
}
```

Look at the types. `"version": "2.4"` is a string because the YAML file quoted it, and `8080` is a number. `yq` only printed the result; no file changed. To save it, send the output into a file with `>` (redirection, which writes the output of a command to a file instead of the screen):

```sh
yq -o json probe.yaml > probe.json
```

The command prints nothing. Check the new file with `jq`, which reads only JSON:

```sh
jq .engine.thrust probe.json
```

```text
0.5
```

`jq` accepts the file, so it is valid JSON.

## From JSON to YAML

The other direction needs both options: `-p json` because the file is JSON, and `-o yaml` because you want YAML. Convert the relay settings:

```sh
yq -p json -o yaml relay.json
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

The result is block style, with no brackets and no quotes. `500m` and `256Mi` need no quotes in YAML, because they do not look like numbers. Save it with `>` the same way:

```sh
yq -p json -o yaml relay.json > relay.yaml
```

## What a conversion keeps and what it loses

A conversion keeps the data: every key, every value, its type and the order of the keys. It does not keep things that only one format has. JSON has no comments, so the comment at the top of `probe.yaml` is gone from `probe.json`. Convert the JSON file back to YAML and compare it with the original. `diff` prints the lines that differ between two files:

```sh
yq -p json -o yaml probe.json > back.yaml
diff probe.yaml back.yaml
```

```text
1d0
< # Settings for the probe telemetry service
```

`1d0` means line 1 of the first file was deleted. The comment is the only difference. Everything else came back exactly as it was. Keep the YAML file as the one people edit, and generate the JSON file from it when a tool needs JSON.

To clean up, remove the files you made:

```sh
rm probe.json relay.yaml back.yaml
```

## Why this matters for cloud native

Kubernetes reads both formats. `kubectl apply -f` accepts a YAML or a JSON manifest, and `kubectl get` prints an object in either format with `-o yaml` or `-o json`. Many people read objects as YAML and use JSON when a script processes them with `jq`.

You now know how to convert between YAML and JSON with `yq -o` and `yq -p`, how to save the result with `>`, and that a conversion keeps the data but drops comments. A graded lab follows, where you convert two files.

## Common pitfalls

> [!WARNING]
> - `yq relay.json` without `-o yaml` prints JSON again, because `yq` picks the output format from the file extension. Name the output format with `-o`.
> - `yq -o json probe.yaml > probe.yaml` empties the file before `yq` reads it, and the file ends up holding only `null`. Never redirect into the file you are reading; write to a new file.
> - Comments are lost when YAML becomes JSON. Keep the YAML file as the source.
> - Check a converted JSON file with `jq .`. If `jq` prints a parse error, the file is not valid JSON.

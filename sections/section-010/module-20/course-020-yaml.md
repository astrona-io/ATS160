# YAML

JSON is exact, but it is not pleasant to write by hand. Every key needs quotes, every level needs brackets, and there is no way to leave a note. YAML was made for files that people write and read. Kubernetes manifests, Docker Compose files and the workflows of many build systems are YAML.

This page shows the probe settings in YAML, how YAML writes each building block, and how YAML relates to JSON.

## One YAML document

YAML stands for "YAML Ain't Markup Language". This course teaches YAML 1.2, the current version of the YAML specification. Many tools still follow the older version, YAML 1.1, and read a few values differently; the rule of thumb on this page works for both.

Move into the `probe` folder and print the probe settings:

```sh
cd ~/probe
cat probe.yaml
```

```text
# Settings for the probe telemetry service
name: probe
version: "2.4"
debug: false
port: 8080
owner: null
engine:
  type: ion
  thrust: 0.5
sensors:
  - camera
  - spectrometer
stations:
  - name: outpost
    channel: 7
  - name: bridge
    channel: 12
```

The file has no curly brackets and no commas. A line that starts with `#` is a comment, and the parser skips it.

## How YAML writes each part

This way of writing YAML, with one value per line and indentation for nesting, is called **block style**.

- A **mapping** is one `key: value` pair per line. The space after the colon is required.
- **Indentation** (spaces at the start of a line) shows nesting. `type` and `thrust` start two spaces further in than `engine`, so they belong to the mapping under `engine`. YAML allows only spaces here, never tab characters.
- A **sequence** (a list) has one item per line, and each item starts with `- `.
- A list of mappings, such as `stations`, starts each mapping with `- `. The keys of one item line up under each other.
- A **scalar** usually needs no quotes. `probe` is a string, `8080` is a number, `false` is a boolean and `null` is no value.

`yq` reads a part of the file by its path, like `jq`. Read the engine mapping:

```sh
yq .engine probe.yaml
```

```text
type: ion
thrust: 0.5
```

`yq` prints the answer as YAML, because the file is YAML.

## Quotes decide the type

Without quotes, YAML looks at a value and decides its type. `8080` becomes a number, and `false` becomes a boolean. The version `2.4` would become the number 2.4, so the file puts it in quotes to keep it a string. `yq` can show the type it found with `tag`:

```sh
yq '.version | tag' probe.yaml
```

```text
!!str
```

`!!str` is YAML's name for a string. Ask for the port:

```sh
yq '.port | tag' probe.yaml
```

```text
!!int
```

`!!int` is an integer, a whole number. The rule of thumb: put a value in quotes when it must stay text but looks like a number, a boolean or null. A version number, a postal code or the word `no` as an answer are common cases.

## Flow style: JSON inside YAML

YAML has a second way to write mappings and lists, called **flow style**. It uses the same brackets as JSON. The file `flow.yaml` uses it:

```sh
cat flow.yaml
```

```text
sensors: [camera, spectrometer]
engine: {type: ion, thrust: 0.5}
```

The `-P` option (pretty print) of `yq` prints the same data in block style:

```sh
yq -P flow.yaml
```

```text
sensors:
  - camera
  - spectrometer
engine:
  type: ion
  thrust: 0.5
```

Flow style is why YAML 1.2 can read almost any JSON document: JSON is flow style with every string in double quotes. A YAML parser reads `relay.json` without any change. Most YAML files use block style, and flow style appears mainly for short lists such as `[camera, spectrometer]`.

You now know how YAML writes mappings, sequences and scalars in block style, why quotes decide a type, and how flow style connects YAML to JSON. Because both formats hold the same tree, a tool can turn one into the other.

## Common pitfalls

> [!WARNING]
> - `key:value` without a space after the colon is not a mapping pair. YAML reads it as one string, `key:value`.
> - Tab characters are not allowed for indentation. Set your editor to insert spaces.
> - A value that looks like a number or a boolean becomes one. Quote `"2.4"`, `"0755"` or `"no"` when they must stay text.
> - Mixing indentation levels breaks the file. All keys of one mapping must start in the same column.

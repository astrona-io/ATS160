# TOML And INI

YAML and JSON are not the only formats you will meet. Many programs use a file with sections in square brackets, such as `[engine]`. Two formats look like this: TOML, which has exact rules and real types, and INI, an older style with almost no rules at all. They look alike, but a program reads them very differently.

This page shows the probe settings in both formats, reads each one with Python, and ends with a table that compares all four formats.

## TOML

TOML stands for "Tom's Obvious Minimal Language", after its author Tom Preston-Werner. Version 1.0 of its specification came out in 2021. Move into the `probe` folder and print the TOML file:

```sh
cd ~/probe
cat probe.toml
```

```text
# Settings for the probe telemetry service
name = "probe"
version = "2.4"
debug = false
port = 8080
sensors = ["camera", "spectrometer"]

[engine]
type = "ion"
thrust = 0.5

[[stations]]
name = "outpost"
channel = 7

[[stations]]
name = "bridge"
channel = 12
```

TOML writes each part of the tree in its own way:

- A pair is `key = value`. Strings always need double quotes, so TOML never guesses a type.
- A **table** (TOML's name for a mapping) starts with its name in square brackets, `[engine]`. The pairs below it belong to it, up to the next table.
- An **array** (a list) uses square brackets on one line, like JSON.
- An **array of tables** (a list of mappings) uses double brackets. Each `[[stations]]` starts one more item of the `stations` list.
- A comment starts with `#`.

Two things are different from YAML. The top-level keys must come before the first table, because every pair after `[engine]` belongs to `engine`. And TOML has **no null value**, so the file leaves out `owner`. A missing key is the only way to say "no value" in TOML.

Python 3.11 and later can read TOML with the `tomllib` module. This command reads the file and prints the data Python got:

```sh
python3 -c 'import tomllib; print(tomllib.load(open("probe.toml", "rb")))'
```

```text
{'name': 'probe', 'version': '2.4', 'debug': False, 'port': 8080, 'sensors': ['camera', 'spectrometer'], 'engine': {'type': 'ion', 'thrust': 0.5}, 'stations': [{'name': 'outpost', 'channel': 7}, {'name': 'bridge', 'channel': 12}]}
```

Python writes a mapping in curly brackets and the boolean as `False`. The data is the same tree as in the YAML file, without `owner`. The types came through: `8080` is a number and `'2.4'` is a string.

## INI

INI files are older than all the other formats here. The name comes from the `.ini` extension of settings files on early Windows systems. Print the INI file:

```sh
cat probe.ini
```

```text
; Settings for the probe telemetry service
[probe]
name = probe
version = 2.4
debug = false
port = 8080
sensors = camera, spectrometer

[engine]
type = ion
thrust = 0.5

[station outpost]
channel = 7

[station bridge]
channel = 12
```

An INI file has **sections** in square brackets and `key = value` lines under each section. A comment starts with `;` or, in many programs, with `#`. That is almost all. INI has no lists, no nesting below one section, no types and no single standard. Each program decides its own details, such as how to write a list. This file writes the sensors as one line with commas, and gives each station its own section.

Python reads INI files with the `configparser` module. This command reads the file and prints the sections and the port:

```sh
python3 -c '
import configparser
config = configparser.ConfigParser()
config.read("probe.ini")
print(config.sections())
print(repr(config["probe"]["port"]))
print(config.getint("probe", "port"))
'
```

```text
['probe', 'engine', 'station outpost', 'station bridge']
'8080'
8080
```

The second line shows the port as `'8080'` in quotes: a string. **Every INI value is a string.** The program must turn it into a number itself, which is what `getint` does in the third line. The same is true for `debug = false` and for the sensors line: the program decides what the text means.

## Compare the four formats

The four files hold almost the same data. The table compares what each format can say.

| Feature | JSON | YAML | TOML | INI |
| --- | --- | --- | --- | --- |
| Comments | no | `#` | `#` | `;` or `#` |
| Types (number, boolean) | yes | yes, from the value | yes | no, all strings |
| Null | `null` | `null` or `~` | no | no |
| Lists | `[ ]` | `- ` or `[ ]` | `[ ]` and `[[ ]]` | no |
| Nesting | any depth | any depth | any depth | one level of sections |
| Strict standard | yes | yes | yes | no |

You meet each format in a different place. JSON is the format of web APIs and of tool output. YAML holds Kubernetes manifests, `compose.yaml` files and many build pipelines. TOML holds `pyproject.toml` in Python projects, `Cargo.toml` in Rust projects, and the `config.toml` of containerd, the container runtime under many Kubernetes nodes. INI-style files hold systemd units, the Quadlet `.container` files that run Podman containers as services, and Git's own settings file.

## Why this matters for cloud native

One container platform uses several formats. A Kubernetes node may run containerd with a TOML configuration, start services from INI-style systemd units, and receive its workloads as YAML manifests. Knowing the rules of each format tells you, for example, that `8080` in a systemd unit is text the program parses, while `8080` in a YAML manifest is already a number.

You now know how TOML writes tables and arrays of tables with real types, why every INI value is a string, and where each of the four formats is used.

## Common pitfalls

> [!WARNING]
> - In TOML, every pair after `[engine]` belongs to the `engine` table. Put the top-level keys before the first table.
> - TOML has no `null`. Leave a key out when it has no value.
> - TOML strings need double quotes: `type = ion` fails, `type = "ion"` works.
> - INI values are always strings. `debug = false` is the text `false`, and the program decides what it means.
> - INI has no single standard. Read the documentation of the program to learn its comment character, its list style and whether keys are case-sensitive.

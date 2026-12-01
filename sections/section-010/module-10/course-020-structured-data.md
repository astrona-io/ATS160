# Structured Data

A flat list of `key=value` lines works for two or three settings. Real programs need more. The probe has an engine with a type and a thrust, a list of sensors, and a list of stations where each station has a name and a channel. A flat list cannot show which values belong together, or how many items a list has.

This page shows the three building blocks that every configuration format uses to hold such data, and how to read one value from a file with `jq`.

## The same settings with structure

Your `probe` folder has a file `settings.json` that holds the probe's settings with structure. Move into the folder and print the file:

```sh
cd ~/probe
cat settings.json
```

```text
{
  "name": "probe",
  "debug": false,
  "port": 9090,
  "owner": null,
  "engine": {
    "type": "ion",
    "thrust": 0.75
  },
  "sensors": ["camera", "magnetometer"],
  "stations": [
    {"name": "outpost", "channel": 4},
    {"name": "bridge", "channel": 9}
  ]
}
```

This file is written in JSON, a format you meet in detail later. For now, look at the shape of the data, not at the brackets and quotes. **Structured data** is data built from a few kinds of parts that can hold each other. Every configuration format in this course uses the same three parts.

## Scalars, mappings and lists

The building blocks have exact names. You meet these names in the YAML specification and in the error messages of tools.

- A **scalar** is one single value. `"probe"` is a **string** (text), `9090` and `0.75` are **numbers**, `false` is a **boolean** (one of the two values true and false), and `null` means "no value".
- A **mapping** is a set of key and value pairs, where each key appears once. The whole file is a mapping with the keys `name`, `debug`, `port`, `owner`, `engine`, `sensors` and `stations`. The value of `engine` is a mapping too, with the keys `type` and `thrust`. JSON calls a mapping an **object**.
- A **list** is an ordered row of values. `sensors` is a list of two strings. YAML calls a list a **sequence**, and JSON calls it an **array**.

A value inside a mapping or a list can itself be a mapping or a list. This is called **nesting**. `stations` is a list of mappings: each item has its own `name` and `channel`. The picture shows the whole file as a tree, with the scalars at the ends of the branches.

![Diagram: the probe settings as a tree of mappings, lists and scalars](images/settings-tree.svg)

The tree is the real content of the file. The brackets, quotes and indentation are only the way one format writes that tree down as text.

## Read one value with jq

`jq` is a command-line tool that reads JSON and prints the parts you ask for. You give it a **path** that starts with `.` (the whole document) and names one key after the other. Read the port:

```sh
jq .port settings.json
```

```text
9090
```

When the value is a mapping, `jq` prints the whole mapping:

```sh
jq .engine settings.json
```

```text
{
  "type": "ion",
  "thrust": 0.75
}
```

Add the next key to go one level deeper into the tree:

```sh
jq .engine.thrust settings.json
```

```text
0.75
```

An item of a list has a number called its **index**. The first item has index `0`, not `1`. Put the index in square brackets:

```sh
jq '.sensors[0]' settings.json
```

```text
"camera"
```

The quotes around the path keep the shell from treating the square brackets as a file name pattern. You can mix keys and indexes. This path reads the name of the second station:

```sh
jq '.stations[1].name' settings.json
```

```text
"bridge"
```

`jq` prints a string in double quotes, because that is how JSON writes a string. The `-r` option (raw output) prints the text alone, which is what you want when a script uses the value:

```sh
jq -r '.stations[1].name' settings.json
```

```text
bridge
```

None of these commands changes `settings.json`. `jq` only reads the file and prints to the terminal.

## Why this matters for Cloud Native

A Kubernetes manifest (a file that describes an object for Kubernetes to create) is structured data of exactly this kind. A Deployment is a mapping, its `containers` field is a list of mappings, and each container has a mapping of settings such as `image` and `ports`. Paths such as `.spec.template.spec.containers[0].image` are how tools and people point at one value in it.

You now know the three building blocks of structured data and how to read one value by its path. The next question is why the text around that data must follow such strict rules.

## Common pitfalls

> [!WARNING]
> - List indexes start at `0`. `.sensors[1]` is the second sensor, `magnetometer`, not the first.
> - `"9090"` in quotes is a string, and `9090` without quotes is a number. They look the same on screen but are different types, and a program that expects a number can reject the string.
> - A path with square brackets needs quotes in the shell: `jq '.sensors[0]' settings.json`. Without them, some shells try to match the brackets against file names.
> - A key that does not exist is not an error in `jq`: `jq .speed settings.json` prints `null`. Check the spelling of a key when you get `null` back.

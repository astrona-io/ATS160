# YAML, JSON, TOML And INI

The settings of a program form a tree of mappings, lists and scalars. A format is the set of rules that writes that tree down as text. There are many formats, and each project picks one. Kubernetes uses YAML, web services send JSON, Python and Rust projects use TOML, and systemd units use an INI-style format.

This module writes the same probe settings in all four formats. You see what each format can say and what it cannot, where you meet each one, and how to convert a file between YAML and JSON with `yq`.

## What you will learn

After this module, you can:

- read and write JSON: objects, arrays, strings in double quotes, numbers, `true`, `false` and `null`;
- read and write the same data in YAML block style, and know that YAML also accepts JSON-style flow style;
- convert a file from YAML to JSON with `yq -o json` and from JSON to YAML with `yq -p json -o yaml`, and say what a conversion loses;
- read TOML tables and INI sections, and explain why every INI value is a string;
- name a place where each of the four formats is used.

## How the module is laid out

You start with **JSON**, the strictest of the four formats. **YAML** writes the same data with indentation instead of brackets. **Convert Between YAML And JSON** turns one format into the other with `yq`, and a graded lab follows it. **TOML And INI** closes the module with the two formats that use sections in square brackets.

## Before you start

You need a terminal and the commands `cd`, `ls`, `cat` and `nano`. You also need the three building blocks of structured data: a scalar is one value (a string, a number, a boolean or null), a mapping is a set of key and value pairs, and a list is an ordered row of values. `jq '.port' file.json` prints the value of the key `port` from a JSON file.

## Your playground

Your playground is a small Ubuntu virtual machine with `jq` 1.8.2, `yq` 4.54.3 and Python 3.12 installed. Your home folder holds one folder, `probe`, with the probe settings in YAML, TOML and INI, the settings of a `relay` service in JSON, and a few small example files.

Start your playground now and keep it running while you read:

<!-- astrona:playground -->

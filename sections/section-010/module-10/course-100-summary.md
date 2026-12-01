# Summary

A program has code and configuration. The code says what the program does and is the same on every machine. The configuration says how it should behave on one machine: which port to use, which server to talk to, whether to write debug output. A value written into the code is hard-coded and needs a code change. A value in a configuration file changes when a person edits the file, and the program reads it the next time it starts.

Real configuration needs structure. Every format in this track builds its data from three parts: scalars (one string, number, boolean or null), mappings (key and value pairs, called objects in JSON) and lists (ordered values, called sequences in YAML and arrays in JSON). Mappings and lists can hold each other, so the data forms a tree. A path such as `.stations[1].name` points at one value in that tree, and `jq` and `yq` print it. List indexes start at `0`.

A parser reads the text of a file, checks it against the rules of its format and builds the tree. A parser never guesses: when a file breaks a rule, it stops with an error that names a line and a column. Configuration files are plain text, so people can read them, compare them and keep their history. Containers and Kubernetes take their configuration from outside the image, mostly as YAML files.

Key facts to remember:

- Code stays the same everywhere; configuration changes per machine.
- Scalar, mapping and list are the three building blocks of structured data.
- `"9090"` is a string and `9090` is a number.
- A parse error names where the parser stopped; the mistake is often just before it.

<!-- astrona:playground:destroy -->

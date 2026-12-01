# Written For People, Read By Programs

A configuration file has two readers. A person opens it in an editor, reads it and changes a value. A program reads it every time it starts and must understand every character. A good configuration format serves both: it is easy for a person to write, and its rules are exact enough that a program never has to guess.

This page shows a format made for people, what happens when a file breaks the rules, and how to read the error a program prints.

## A parser turns text into data

A program never works with the text of a file directly. It first runs a **parser**: code that reads text in one format, checks it against the rules of that format, and builds the tree of mappings, lists and scalars from it. Every program that reads JSON has a JSON parser, and every program that reads YAML has a YAML parser.

Your `probe` folder holds the same settings in YAML, a format made to be easy for people to read. Move into the folder and print it:

```sh
cd ~/probe
cat settings.yaml
```

```text
# Settings for the probe
name: probe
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
  - name: bridge
    channel: 9
```

There are no curly brackets and almost no quotes. Indentation (the spaces at the start of a line) shows which keys belong to `engine`, and a `-` at the start of a line marks one item of a list. The first line is a comment, which JSON does not allow.

`yq` is a command-line tool for YAML that works like `jq`. It takes the same kind of path. Read the second station from the YAML file:

```sh
yq '.stations[1].name' settings.yaml
```

```text
bridge
```

The answer is the same as from the JSON file, because both files hold the same tree. The text is different; the data is the same.

## A program cannot guess

People can read text with small mistakes and still understand it. A parser cannot. If a file breaks one rule, the parser stops and reports an error, and the program usually refuses to start. This is on purpose: a program that guesses might run with a wrong setting and nobody would notice.

The file `broken.json` has one small mistake. Print it:

```sh
cat broken.json
```

```text
{
  "name": "probe",
  "port": 9090,
}
```

Ask `jq` for the name:

```sh
jq .name broken.json
```

```text
jq: parse error: Expected another key-value pair at line 4, column 1
```

The error names a place: **line 4, column 1**, which means the fourth line and the first character on it. That is the `}`. The parser saw a comma after `9090`, so it expected another key and value pair, and found the end of the mapping instead. JSON does not allow a comma after the last item. The real mistake is often just before the place the parser names, so look at the line above too.

The YAML file `broken.yaml` also has one mistake:

```sh
cat broken.yaml
```

```text
name: probe
engine:
  type: ion
 thrust: 0.75
```

Ask `yq` for the name:

```sh
yq .name broken.yaml
```

```text
Error: bad file 'broken.yaml': go-yaml load error in parser (while parsing a block mapping) at L1.C1-L4.C2: did not find expected key
```

`L4.C2` means line 4, column 2. The line `thrust: 0.75` starts with one space, while `type` starts with two. In YAML, keys of the same mapping must start in the same column, so the parser cannot tell whether `thrust` belongs to `engine` or to the top level. It stops instead of guessing.

## Fix the mistake

Open `broken.json` in `nano` and remove the comma after `9090`, so the file reads:

```text
{
  "name": "probe",
  "port": 9090
}
```

Save the file and close `nano`. Run the same command again:

```sh
jq .name broken.json
```

```text
"probe"
```

The parser now accepts the file. To see the error again, put the comma back. For practice, fix `broken.yaml` the same way: give `thrust` two spaces, like `type`.

## Why the files are plain text

Configuration files are plain text, not a special binary file. You can print them with `cat`, edit them with any editor, compare two versions with `diff` and keep their history in a version control system such as Git. A reviewer can read a change to one setting line by line before it reaches a real system.

## Why this matters for cloud native

Kubernetes manifests, Docker Compose files (`compose.yaml`) and the configuration of most cloud native tools are written in YAML. `kubectl`, the Kubernetes command-line tool, also accepts JSON, because every Kubernetes object is the same tree of mappings, lists and scalars. A broken manifest fails in the parser, and `kubectl` prints the number of the line where the parser gave up.

You now know what a parser does, why a configuration format needs exact rules, and how to read a parse error by its line and column. With that, you can tell structured data apart from the text format that writes it down.

## Common pitfalls

> [!WARNING]
> - JSON allows no comma after the last item of a mapping or a list, and no comments. Both are common mistakes when you edit JSON by hand.
> - In YAML, indentation is part of the data. One space too few or too many moves a key into another mapping or breaks the file.
> - The line and column in an error mark where the parser gave up, not always where the mistake is. Look at the lines just before it too.
> - A program that refuses to start often prints a parse error first. Read the first error line before you change anything else.

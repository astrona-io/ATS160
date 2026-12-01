# JSON

JSON is the format that programs use most often to send data to each other. Web services answer in JSON, many tools print JSON, and Kubernetes stores its objects as JSON inside. It is a good first format to learn, because its rules are few and strict.

This page shows how JSON writes each building block of structured data, and the three rules that catch most people.

## One JSON document

JSON stands for JavaScript Object Notation. It was taken from the JavaScript language, but every programming language can read it today. Its rules are written in a short standard, RFC 8259.

Your `probe` folder holds the settings of a `relay` service as JSON. Move into the folder and print the file:

```sh
cd ~/probe
cat relay.json
```

```text
{"name": "relay", "enabled": true, "retries": 3, "targets": ["outpost", "bridge"], "limits": {"cpu": "500m", "memory": "256Mi"}}
```

The whole document is on one line. JSON does not care about line breaks or spaces between its parts, so a program can write it this way. For people, `jq .` prints it with one value per line. The path `.` means the whole document:

```sh
jq . relay.json
```

```text
{
  "name": "relay",
  "enabled": true,
  "retries": 3,
  "targets": [
    "outpost",
    "bridge"
  ],
  "limits": {
    "cpu": "500m",
    "memory": "256Mi"
  }
}
```

`jq` only printed the file in a new layout. The file on disk is still one line.

## How JSON writes each part

Every part of the tree has exactly one way to be written in JSON:

- An **object** (a mapping) sits in curly brackets `{ }`. Each pair is a key in double quotes, a colon and a value. A comma separates the pairs.
- An **array** (a list) sits in square brackets `[ ]`, with a comma between the items.
- A **string** sits in double quotes: `"relay"`, `"500m"`.
- A **number** has no quotes: `3`, `0.5`.
- The booleans are `true` and `false`, and "no value" is `null`, all in lower case and without quotes.

Because a string always has quotes, JSON never has to guess a type. `"3"` is always text, and `3` is always a number. The memory limit `"256Mi"` is a string, because JSON numbers cannot hold letters.

## Three rules that catch people

JSON is strict on purpose. Three rules cause most of the errors you will see.

First, keys and strings need **double quotes**. Single quotes are not JSON. Second, JSON has **no comments**: there is no way to write a note that the parser skips. Third, there is **no comma after the last item** of an object or an array.

The file `notes.json` breaks the second rule. Print it:

```sh
cat notes.json
```

```text
{
  "name": "probe",
  // the port
  "port": 9090
}
```

Ask `jq` to read it:

```sh
jq . notes.json
```

```text
jq: parse error: Invalid numeric literal at line 3, column 5
```

The parser does not know the `//` comment, so it tries to read the line as a value and fails at line 3. The message talks about a number because the parser guessed that a value without quotes must be a number. To fix the file, open it in `nano` and delete the comment line. If the note matters, keep it in a separate text file or in a key such as `"description"`.

## Where you meet JSON

JSON is the language of web APIs (programming interfaces that programs call over HTTP). Many tools print JSON when you ask for output that a program can read, for example `kubectl get pod -o json`. Some configuration files use JSON too, such as `package.json` in JavaScript projects and the `daemon.json` file of Docker. Because JSON has no comments, people often prefer YAML or TOML for files they edit by hand.

You now know how JSON writes objects, arrays, strings, numbers, booleans and null, and the three rules that break most JSON files. The same data looks quite different in YAML.

## Common pitfalls

> [!WARNING]
> - Single quotes are not JSON. `{'name': 'probe'}` fails with `Invalid string literal; expected ", but got '`.
> - JSON has no comments. `//` and `#` lines both break the file.
> - A comma after the last item fails with `Expected another key-value pair` or a similar error that points at the closing bracket.
> - `True`, `FALSE` and `Null` are not JSON. The three words are lower case only.

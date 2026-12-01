# Summary

YAML, JSON, TOML and INI are four ways to write configuration as text. JSON is strict: objects in curly brackets, arrays in square brackets, strings in double quotes, the words `true`, `false` and `null`, no comments and no comma after the last item. It is the format of web APIs and tool output.

YAML writes the same tree with indentation. In block style, each `key: value` pair has its own line, nesting is shown with spaces (never tabs), and each list item starts with `- `. YAML decides the type of a value without quotes, so quote a value that must stay text but looks like a number or a boolean. YAML also has a flow style with JSON's brackets, which is why a YAML 1.2 parser reads almost any JSON file.

`yq` converts between the two. `yq -o json file.yaml` prints JSON, and `yq -p json -o yaml file.json` prints YAML. Use `>` to save the result in a new file, never in the file you read. A conversion keeps every key, value, type and the key order, but comments are lost on the way to JSON.

TOML and INI both use sections in square brackets. TOML has exact rules and real types, double-quoted strings, tables, arrays and arrays of tables, but no null. INI has sections and `key = value` lines and nothing more: every value is a string, there are no lists, and each program sets its own details.

Key facts to remember:

- JSON: no comments, no trailing comma, double quotes only.
- YAML: spaces not tabs, a space after the colon, quotes to keep a string.
- `yq -o json` and `yq -p json -o yaml` convert; `jq .` checks that JSON is valid.
- TOML has types but no null; INI values are always strings.

<!-- astrona:playground:destroy -->

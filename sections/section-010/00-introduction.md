# Data Formats

Every program needs settings: the port it listens on, the server it talks to, whether it writes extra debug output. Programs read these settings from configuration files, and those files follow a format. This section explains why configuration files exist and how the common formats write the same data. It is the base for everything else in the YAML & Config Fundamentals track.

The section starts with the idea of a configuration file. You learn why settings live outside the code of a program, how structured data is built from single values, mappings and lists, and why a configuration format must be easy for a person to write and exact enough for a program to read.

Next, you meet the four formats you will see most often: YAML, JSON, TOML and INI. You write the same settings in each one, see which features each format has and which it lacks, and learn where each format is used. You also convert a file from YAML to JSON and back with `yq`, a command-line tool for YAML.

## What you will learn

When you finish this section, you will be able to:

- Explain why programs read their settings from configuration files and not from their code.
- Describe structured data as scalars, mappings and lists, and read one value from a file with `jq` and `yq`.
- Explain what a parser does and read a parse error.
- Write the same data in YAML, JSON, TOML and INI, and name a place where each format is used.
- Convert a file between YAML and JSON with `yq`, and say what a conversion keeps and what it loses.

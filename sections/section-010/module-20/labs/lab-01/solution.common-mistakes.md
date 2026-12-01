---
title: Common Mistakes
order: 1
summary: The mistakes that keep a check red in this lab, and how to fix each one.
---

# Common Mistakes

Each mistake below keeps one check red. The fix is one command.

## relay.yaml still has brackets

`yq relay.json > relay.yaml` keeps JSON as the output format, because the input file ends in `.json`. The file then holds JSON with curly and square brackets, and the `relay-yaml` check fails. Name the output format: `yq -p json -o yaml relay.json > relay.yaml`.

## probe.json has the wrong types

A JSON file written by hand often loses a type. `"version": 3.1` without quotes is a number, and `"port": "9090"` with quotes is a string. The `probe-json` check compares types as well as values. Let `yq` write the file: `yq -o json probe.yaml > probe.json`.

## probe.yaml or relay.json is empty or changed

`yq -o json probe.yaml > probe.yaml` empties the file before `yq` reads it, and the `sources-kept` check fails. The lab cannot recreate the source files. Run `astrona reset` to build the lab again from the start, then write the results to new file names.

## A file is in the wrong folder

The checks look only in `~/probe-160-010-02-01`. Run `cd ~/probe-160-010-02-01` before the `yq` commands, or move the files there with `mv`.

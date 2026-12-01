# Why Configuration Formats Exist

A program has two kinds of content: the code that says what it does, and the settings that say how it should do it on this machine. The code stays the same everywhere. The settings change from one machine to the next, so they live in a separate file that a person can edit without touching the code.

This module explains why that split exists, how the data in a configuration file is built, and why a configuration format has strict rules. It is a reading module: you follow the steps in your playground, and a knowledge check closes the module.

## What you will learn

After this module, you can:

- explain the difference between code and configuration, and why settings live in a separate file;
- describe structured data as scalars (single values), mappings (key and value pairs) and lists (ordered values), and draw it as a tree;
- read one value from a JSON file with `jq` and from a YAML file with `yq`;
- explain what a parser does, why a configuration file can hold comments, and how to read a parse error.

## How the module is laid out

You start with **Settings Outside The Code**, which compares a script with a value written into its code and a script that reads the same value from a file. **Structured Data** shows the building blocks of every configuration format and how to read one value with `jq`. **Written For People, Read By Programs** shows why a format needs exact rules, what a parse error looks like, and where these files appear in containers and Kubernetes. A knowledge check closes the module.

## Before you start

You need a terminal and the commands `cd`, `ls` and `cat`. You also need to know that a script is a text file with commands that the shell runs one after the other. You do not need to know any configuration format yet.

## Your playground

Your playground is a small Ubuntu virtual machine with `jq` 1.8.2 and `yq` 4.54.3 installed. Your home folder holds one folder, `probe`, with two small shell scripts, a settings file in three formats, and two files with mistakes in them.

Start your playground now and keep it running while you read:

<!-- astrona:playground -->

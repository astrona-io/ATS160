# Settings Outside The Code

A program often runs on many machines. On a test machine it talks to a test server, and on the real system it talks to the real one. If the name of that server is written into the code, someone must change the code for every machine. That is slow, and every change to code can break something.

This page compares two versions of the same small script. The first has its settings written into the code. The second reads them from a configuration file.

## A value written into the code

Your playground has a folder `probe` with two shell scripts. Move into it:

```sh
cd ~/probe
```

The first script, `report-v1.sh`, prints where the probe sends its report. Print the script with `cat`:

```sh
cat report-v1.sh
```

```text
#!/bin/sh
# Sends a status report. The station and port are written into the code.
echo "Sending the probe report to outpost on port 9090"
```

The station name `outpost` and the port `9090` sit inside the code. A value like this is called **hard-coded**: the only way to change it is to edit the program itself. Run the script:

```sh
./report-v1.sh
```

```text
Sending the probe report to outpost on port 9090
```

To send the report to another station, you would have to edit `report-v1.sh`. On a real program, that means a new build and a new release for one changed name.

## The same values in a configuration file

**Configuration** is the set of settings that tells a program how to behave on one machine. A **configuration file** is a plain text file that holds that configuration. The program reads the file when it starts, so you change its behaviour by editing the file, not the code.

The second script, `report.sh`, reads its settings from `report.conf`. Print the configuration file:

```sh
cat report.conf
```

```text
# Where the probe sends its report
station=outpost
port=9090
```

Each line holds one setting. The part before `=` is the **key**, the name of the setting. The part after `=` is the **value**. The line that starts with `#` is a **comment**: a note for people, which the program skips. Now print the script:

```sh
cat report.sh
```

```text
#!/bin/sh
# Sends a status report. The station and port come from report.conf.
. ./report.conf
echo "Sending the probe report to $station on port $port"
```

The `.` command reads `report.conf` and runs each line as a shell command, so `station=outpost` sets a shell variable named `station`. The `echo` line then prints the values of `$station` and `$port`. Run the script:

```sh
./report.sh
```

```text
Sending the probe report to outpost on port 9090
```

The output is the same as before. The difference is where the values come from.

## Change a setting, not the code

Open `report.conf` in `nano` and change the station line to:

```text
station=bridge
```

Save the file with Ctrl+O and Enter, and close `nano` with Ctrl+X. Run the same script again:

```sh
./report.sh
```

```text
Sending the probe report to bridge on port 9090
```

The script did not change, but its behaviour did. The configuration file on disk changed, and the script read the new value when it started. To undo the change, open `report.conf` again and set the station back to `outpost`.

This split is the reason configuration files exist. The same code runs on every machine, and each machine has its own configuration file. A program can also take settings from **environment variables** (named values the shell passes to every program it starts) and from **command-line options** such as `--port 9090`. A configuration file is the best place when there are many settings, or when they need comments and structure.

## Why this matters for Cloud Native

A container image holds the code of a program and is built once. The same image runs on a laptop, in a test cluster and in production. Each place gives the container its own configuration from outside the image: a configuration file mounted into the container, or environment variables. Kubernetes stores such files in an object called a ConfigMap. None of that works unless the program reads its settings from outside its code.

You now know the difference between code and configuration, and why settings live in a file a person can edit. The settings in `report.conf` are a flat list of keys and values. Real programs need more structure than that.

## Common pitfalls

> [!WARNING]
> - A hard-coded value looks harmless in a small script, but every change to it is a change to the code. Move a value to the configuration when it differs between machines.
> - `report.conf` is read as shell commands. `station = bridge` with spaces around `=` is not a variable assignment in the shell, and the script fails with `station: not found`. Other formats allow those spaces; this one does not.
> - Editing a configuration file changes nothing in a program that is already running. Most programs read their configuration only when they start, so restart the program after a change.

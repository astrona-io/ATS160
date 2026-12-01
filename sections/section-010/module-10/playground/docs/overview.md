# Guided Practice: Settings, Structure And Parsers

This is a playground, not a lab. Nothing is graded. Use it to follow the commands on the module pages.

## Starting state

The virtual machine runs Ubuntu 24.04 with `jq` 1.8.2 and `yq` 4.54.3. You are logged in as the user `student`. Your home folder holds one folder, `probe`, with these files:

- `report-v1.sh`, a script with its settings written into the code;
- `report.sh` and `report.conf`, the same script with its settings in a configuration file;
- `settings.json` and `settings.yaml`, the probe settings with structure, in JSON and in YAML;
- `broken.json` and `broken.yaml`, two files with one mistake each.

The terminal starts in another folder, so move into `probe` first:

```sh
cd ~/probe
```

## Things to try

1. Run `./report-v1.sh` and `./report.sh`, then change the station in `report.conf` and run `./report.sh` again.
2. Read single values from `settings.json` with `jq`, for example `jq .engine.thrust settings.json` and `jq -r '.stations[1].name' settings.json`.
3. Read the same values from `settings.yaml` with `yq`.
4. Run `jq .name broken.json` and `yq .name broken.yaml`, read the line and column in each error, and fix both files in `nano`.
5. Ask for a key that does not exist, such as `jq .speed settings.json`, and look at the answer.

## Clean up

Nothing here touches anything outside the `probe` folder. To start over, end the playground and start it again. The playground is removed when you finish the module.

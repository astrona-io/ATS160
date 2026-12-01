#!/usr/bin/env bash
# Checks that the example files and the YAML tools are in place. Grades nothing.
set -euo pipefail
sudo test -e /home/student/probe/probe.yaml
sudo test -e /home/student/probe/relay.json
sudo test -e /home/student/probe/probe.toml
sudo test -e /home/student/probe/probe.ini
command -v jq yq >/dev/null

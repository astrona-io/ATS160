#!/usr/bin/env bash
# Runs inside the lab VM from /opt/astrona-lab, as the astrona user.
# Installs the pinned YAML tools and builds the starting state as student.
set -euo pipefail
lab="ats-160-lab-010-02-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM %s\n' "$lab" >&2
  exit 1
fi
lab_directory="$(cd "$(dirname "$0")/.." && pwd)"
source "$lab_directory/bootstrap/helpers.sh"
install_yaml_tools
workspace=/home/student/probe-160-010-02-01
sudo rm -rf "$workspace"
student_file "$workspace/probe.yaml" <<'FILE'
# Telemetry settings for the probe
name: probe
version: "3.1"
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
  - name: starfleet
    channel: 9
FILE
student_file "$workspace/relay.json" <<'FILE'
{"name": "relay", "enabled": true, "retries": 3, "targets": ["outpost", "bridge"], "limits": {"cpu": "500m", "memory": "256Mi"}}
FILE
# The graders compare the two source files with these checksums.
as_student sh -c "cd '$workspace' && sha256sum probe.yaml relay.json" | sudo tee /opt/astrona-lab/testing/sources.sha256 >/dev/null

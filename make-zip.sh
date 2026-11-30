#!/bin/sh
# Rebuild one zip per skill for the Claude app after editing a skill.
# Each skill is a folder with a SKILL.md; its zip holds that folder at its root.
set -e
cd "$(dirname "$0")"
for skill in */SKILL.md; do
  name=$(dirname "$skill")
  rm -f "$name.zip"
  zip -r -X "$name.zip" "$name" -x '*.DS_Store' >/dev/null
  echo "built $name.zip"
done

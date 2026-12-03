#!/bin/sh
set -eu

CDPATH= cd "$(dirname "$0")/.."
staging=$(mktemp -d "${TMPDIR:-/tmp}/leaf-skills.XXXXXX")
trap 'rm -rf "$staging"' EXIT

set -- leaf leaf-config leaf-plan leaf-review leaf-sim
for skill do
    leaf agent skill "$skill" > "$staging/$skill"
    test -s "$staging/$skill"
done

for skill do
    mkdir -p "skills/$skill"
    if ! cmp -s "$staging/$skill" "skills/$skill/SKILL.md"; then
        mv "$staging/$skill" "skills/$skill/SKILL.md"
    fi
done

#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
examples=skills/apple-foundation-models/examples
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
export CLANG_MODULE_CACHE_PATH="$scratch/modules"
xcrun swiftc -swift-version 6 "$examples/Evidence.swift" "$examples/Extract.swift" \
    "$examples/CatalogueTool.swift" "$examples/Profiles.swift" tests/ModelSmoke.swift -o "$scratch/smoke"
"$scratch/smoke"

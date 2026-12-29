#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
examples=skills/apple-foundation-models/examples
sdk=$(xcrun --sdk iphoneos --show-sdk-path)
platform=$(xcrun --sdk iphoneos --show-sdk-platform-path)
toolchain=$(dirname "$(xcrun --find swiftc)")/..
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
export CLANG_MODULE_CACHE_PATH="$scratch/modules"
xcrun swiftc -swift-version 6 -sdk "$sdk" -target arm64-apple-ios26.0 -typecheck \
    "$examples/Evidence.swift" "$examples/Extract.swift" "$examples/Stream.swift" "$examples/CatalogueTool.swift"
xcrun swiftc -swift-version 6 -sdk "$sdk" -target arm64-apple-ios27.0 -typecheck \
    -plugin-path "$toolchain/lib/swift/host/plugins/testing" \
    -F "$platform/Developer/Library/Frameworks" -I "$platform/Developer/usr/lib" "$examples"/*.swift
xcrun swiftc -swift-version 6 "$examples/Evidence.swift" tests/EvidenceChecks.swift -o "$scratch/checks"
"$scratch/checks"
xcrun swiftc -swift-version 6 "$examples/CatalogueTool.swift" tests/ToolChecks.swift -o "$scratch/tools"
"$scratch/tools"

#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"

if command -v claude >/dev/null 2>&1; then
    exec claude
else
    echo "Claude Code was not found in PATH."
    exit 1
fi

#!/usr/bin/env bash
# tail/make.sh <projet> [en] → output/<nom>/<nom>_en.mp4
ENGINE=tail exec "$(cd "$(dirname "$0")" && pwd)/../bite/make.sh" "$@"

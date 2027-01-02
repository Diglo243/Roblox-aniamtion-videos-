#!/usr/bin/env bash
# explain/make.sh <projet> [en] → output/<nom>/<nom>_en.mp4
ENGINE=explain exec "$(cd "$(dirname "$0")" && pwd)/../bite/make.sh" "$@"

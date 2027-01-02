#!/usr/bin/env bash
# tongue/make.sh <projet> [en] → output/<nom>/<nom>_en.mp4
ENGINE=tongue exec "$(cd "$(dirname "$0")" && pwd)/../bite/make.sh" "$@"

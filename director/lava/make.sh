#!/usr/bin/env bash
# lava/make.sh <projet> [en] → output/<nom>/<nom>_en.mp4
ENGINE=lava exec "$(cd "$(dirname "$0")" && pwd)/../bite/make.sh" "$@"

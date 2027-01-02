#!/usr/bin/env bash
# claw2/make.sh <projet> [en] → output/<nom>/<nom>_en.mp4
ENGINE=claw2 exec "$(cd "$(dirname "$0")" && pwd)/../bite/make.sh" "$@"

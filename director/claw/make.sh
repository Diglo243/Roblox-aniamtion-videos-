#!/usr/bin/env bash
# claw/make.sh <projet> [en] → output/<nom>/<nom>_en.mp4
ENGINE=claw exec "$(cd "$(dirname "$0")" && pwd)/../bite/make.sh" "$@"

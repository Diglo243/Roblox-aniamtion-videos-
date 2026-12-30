#!/usr/bin/env bash
# ram/make.sh <projet> [en] → output/<nom>/<nom>_en.mp4
ENGINE=ram exec "$(cd "$(dirname "$0")" && pwd)/../bite/make.sh" "$@"

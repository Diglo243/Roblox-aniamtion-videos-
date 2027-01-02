#!/usr/bin/env bash
# acid/make.sh <projet> [en] → output/<nom>/<nom>_en.mp4
ENGINE=acid exec "$(cd "$(dirname "$0")" && pwd)/../bite/make.sh" "$@"

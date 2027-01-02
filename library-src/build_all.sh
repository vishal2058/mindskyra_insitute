#!/bin/sh
# Rebuild every page in the right order.  Run from anywhere:  sh library-src/build_all.sh
# (after changing questions or answers, run board-src/build_share.py first: PDFs and share pictures)
cd "$(dirname "$0")" && python3 board-src/build_board.py && python3 board-src/build_local.py && python3 build.py && python3 board-src/build_mocks.py --hub && python3 seo.py

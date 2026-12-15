#!/bin/sh
# usage: render.sh file.typ outprefix  (PNG для проверки глазами)
cd "$(dirname "$0")/.." && PYTHONPATH=/private/tmp/claude-501/s/213403877552/scratchpad/pylib python3 -c "
import typst,sys
f=sys.argv[1];typst.compile(f,f.replace('.typ','.pdf'));typst.compile(f,sys.argv[2]+'{n}.png',format='png',ppi=75)" "$1" "$2"

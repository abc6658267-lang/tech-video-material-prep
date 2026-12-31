#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p blender
if [ ! -e blender/D1.mp4 ]; then
  cat parts/D1.mp4.00 parts/D1.mp4.01 parts/D1.mp4.02 parts/D1.mp4.03 parts/D1.mp4.04 parts/D1.mp4.05 parts/D1.mp4.06 parts/D1.mp4.07 parts/D1.mp4.08 > blender/D1.mp4.tmp
  [ "$(wc -c < blender/D1.mp4.tmp)" -eq 30191512 ]
  mv -n blender/D1.mp4.tmp blender/D1.mp4
fi
[ "$(wc -c < blender/D1.mp4)" -eq 30191512 ]
if [ ! -e blender/D2.mp4 ]; then
  cat parts/D2.mp4.00 parts/D2.mp4.01 parts/D2.mp4.02 parts/D2.mp4.03 parts/D2.mp4.04 parts/D2.mp4.05 parts/D2.mp4.06 > blender/D2.mp4.tmp
  [ "$(wc -c < blender/D2.mp4.tmp)" -eq 23450276 ]
  mv -n blender/D2.mp4.tmp blender/D2.mp4
fi
[ "$(wc -c < blender/D2.mp4)" -eq 23450276 ]
if [ ! -e blender/D3.mp4 ]; then
  cat parts/D3.mp4.00 parts/D3.mp4.01 parts/D3.mp4.02 parts/D3.mp4.03 parts/D3.mp4.04 parts/D3.mp4.05 parts/D3.mp4.06 parts/D3.mp4.07 > blender/D3.mp4.tmp
  [ "$(wc -c < blender/D3.mp4.tmp)" -eq 28000679 ]
  mv -n blender/D3.mp4.tmp blender/D3.mp4
fi
[ "$(wc -c < blender/D3.mp4)" -eq 28000679 ]
echo 'Done. Open the blender folder.'

#!/usr/bin/env bash
# Build lossless 16:9 masters from Tears of Steel (CC-BY 3.0, Blender Foundation) 4K TIFF frames on media.xiph.org.
# Three 5-second scenes (120 frames at 24 fps), centre-cropped from 4096x1714 to 3048x1714 (16:9),
# scaled with lanczos to 2560x1440, 1920x1080 and 1280x720, 8-bit 4:2:0 BT.709, stored as FFV1 (lossless).
#   WORK=~/vbench ./prepare.sh
set -euo pipefail
WORK=${WORK:-$HOME/vbench}
BASE=https://media.xiph.org/tearsofsteel/tearsofsteel-4k-tiff
declare -A START=( [dialogue]=4561 [street]=6241 [action]=11161 )
N=120
mkdir -p "$WORK/masters"
for scene in dialogue street action; do
  s=${START[$scene]}
  if [ -f "$WORK/masters/$scene-720.mkv" ]; then continue; fi
  tmp="$WORK/tiff-$scene"; mkdir -p "$tmp"
  seq $s $((s+N-1)) | xargs -P4 -I{} sh -c 'f=$(printf "graded_edit_%05d.tif" {}); [ -s "'"$tmp"'/$f" ] || curl -sf -o "'"$tmp"'/$f" "'"$BASE"'/$f"'
  [ "$(ls "$tmp" | wc -l)" -eq $N ] || { echo "missing frames for $scene" >&2; exit 1; }
  for h in 1440 1080 720; do
    w=$((h*16/9))
    nice ffmpeg -hide_banner -loglevel error -y -framerate 24 -start_number $s -i "$tmp/graded_edit_%05d.tif" -frames:v $N \
      -vf "crop=3048:1714:524:0,scale=${w}:${h}:flags=lanczos:out_color_matrix=bt709,format=yuv420p" \
      -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:v ffv1 -level 3 "$WORK/masters/$scene-$h.mkv"
  done
  rm -rf "$tmp"
done
ls -la "$WORK/masters"

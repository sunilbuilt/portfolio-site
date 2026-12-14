#!/bin/bash
# Flow clip on flat green -> B&W WebP frames with alpha for the About stage (scroll scrubs them).
# usage: tools/build_avatar_seq.sh <flow.mp4> [fps]     (this ffmpeg has no libwebp, so PIL writes the WebP)
set -e
IN="$1"; FPS="${2:-15}"; OUT="$(cd "$(dirname "$0")/.." && pwd)/media/profile/seq"; TMP="$(mktemp -d)"
mkdir -p "$OUT"; rm -f "$OUT"/f*.webp
ffmpeg -nostdin -v error -i "$IN" -vf "fps=$FPS,scale=720:1280,chromakey=0x00FF00:0.28:0.05,despill=type=green:mix=0.7:expand=0.25,format=rgba,hue=s=0,eq=contrast=1.12:brightness=0.03" \
  -start_number 0 "$TMP/f%03d.png"
python3 -I -c "
import sys,glob,os
from PIL import Image
for p in sorted(glob.glob(sys.argv[1]+'/f*.png')):
    Image.open(p).save(os.path.join(sys.argv[2], os.path.basename(p)[:-4]+'.webp'), 'WEBP', quality=80, method=4)
" "$TMP" "$OUT"
rm -rf "$TMP"; echo "frames: $(ls "$OUT" | wc -l)"; du -sh "$OUT"

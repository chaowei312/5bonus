#!/usr/bin/env bash
# Assemble the final video with ffmpeg.  Use this only as a fallback if you
# don't have DaVinci Resolve / Kdenlive available; the editor route gives
# you control over hand-animated math overlays which this script cannot
# do for you.
#
# Expected layout (run from HW-5.2/):
#   assets/clips/shot_1.mp4 ... shot_6.mp4  (6 video files; shot_5 may be a still)
#   assets/audio/narration.mp3
#   assets/audio/bed.mp3                    (optional)
#
# Outputs:
#   assets/final/lighthouse_calculus.mp4
set -euo pipefail

ASSETS=assets
CLIPS=$ASSETS/clips
AUDIO=$ASSETS/audio
FINAL=$ASSETS/final
mkdir -p "$FINAL"

# Required clips
for i in 1 2 3 4 5 6; do
  if [[ ! -f "$CLIPS/shot_${i}.mp4" ]]; then
    echo "missing $CLIPS/shot_${i}.mp4 — generate the shot first" >&2
    exit 1
  fi
done

# Concat list (use the file: protocol so spaces are safe)
LIST="$CLIPS/concat.txt"
{
  for i in 1 2 3 4 5 6; do
    echo "file '$(realpath "$CLIPS/shot_${i}.mp4")'"
  done
} > "$LIST"

# 1. Concat clips losslessly into a single video stream
ffmpeg -y -f concat -safe 0 -i "$LIST" \
  -c copy "$FINAL/_video_only.mp4"

# 2. Mix narration + (optional) music bed
NARR="$AUDIO/narration.mp3"
BED="$AUDIO/bed.mp3"
if [[ -f "$BED" ]]; then
  # ducked sidechain mix
  ffmpeg -y -i "$NARR" -i "$BED" -filter_complex "
      [1:a]volume=0.35[bed];
      [bed][0:a]sidechaincompress=threshold=0.05:ratio=8:attack=20:release=300[ducked];
      [0:a][ducked]amix=inputs=2:duration=first:dropout_transition=0[mix]
  " -map "[mix]" -ac 2 -ar 48000 -c:a aac -b:a 256k "$FINAL/_audio_mix.m4a"
  AUDIO_TRACK="$FINAL/_audio_mix.m4a"
else
  AUDIO_TRACK="$NARR"
fi

# 3. Mux video + audio (use shortest so we don't run past narration)
ffmpeg -y -i "$FINAL/_video_only.mp4" -i "$AUDIO_TRACK" \
  -c:v copy -c:a aac -b:a 256k -shortest \
  "$FINAL/lighthouse_calculus.mp4"

# 4. Cleanup intermediates
rm -f "$FINAL/_video_only.mp4" "$FINAL/_audio_mix.m4a" "$LIST"

echo "wrote $FINAL/lighthouse_calculus.mp4"
ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 \
  "$FINAL/lighthouse_calculus.mp4"

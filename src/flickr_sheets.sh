#!/bin/sh
# Contact sheets of Flickr thumbnails, one sheet per city night (CRITERIA.md,
# sections of 2026-12-14, geotagged photos and the Flickr amendment).
#   sh flickr_sheets.sh fetch LIST OUTDIR    download thumbnails (any machine
#                                            Flickr's image server accepts)
#   sh flickr_sheets.sh montage OUTDIR       build sheets (needs ImageMagick)
# LIST: lines "key<TAB>server/id_secret,server/id_secret,..." (key = city|year),
# already shuffled. Night n gets the neutral sheet id sNNN (sheet-keys.tsv);
# tiles are numbered 1..k in list order, so the rater sees no city or year.
set -u
mode=$1
if [ "$mode" = fetch ]; then
  LIST=$2; OUT=$3
  mkdir -p "$OUT/thumbs"; : > "$OUT/sheet-keys.tsv"; : > "$OUT/tiles.tsv"
  n=0
  while IFS="$(printf '\t')" read -r key ids; do
    n=$((n+1)); sid=$(printf 's%03d' "$n")
    printf '%s\t%s\n' "$sid" "$key" >> "$OUT/sheet-keys.tsv"
    i=0
    for p in $(echo "$ids" | tr ',' ' '); do
      i=$((i+1)); f="$OUT/thumbs/${sid}_$(printf '%02d' "$i").jpg"
      printf '%s\t%s\t%s\n' "$sid" "$i" "$p" >> "$OUT/tiles.tsv"
      curl -s -m 30 -o "$f" "https://live.staticflickr.com/${p}_n.jpg"
      # keep only real JPEG files (an error page is text)
      head -c 3 "$f" 2>/dev/null | od -An -tx1 | grep -q 'ff d8 ff' || rm -f "$f"
      sleep 0.5
    done
  done < "$LIST"
elif [ "$mode" = montage ]; then
  OUT=$2
  for sid in $(cut -f1 "$OUT/sheet-keys.tsv"); do
    args=""
    for f in "$OUT"/thumbs/${sid}_*.jpg; do
      [ -e "$f" ] || continue
      i=$(basename "$f" .jpg); i=${i#${sid}_}; i=${i#0}
      args="$args -label $i $f"
    done
    [ -n "$args" ] && montage $args -tile 5x -geometry 320x240+4+4 \
      -pointsize 22 "$OUT/$sid.jpg"
  done
fi

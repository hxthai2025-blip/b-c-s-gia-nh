#!/bin/bash
# Kết xuất toàn bộ video. Cần: node + playwright (Chromium), ffmpeg, fluidsynth và bộ tiếng FluidR3 GM.
#   ./xuat.sh <thư mục tạm>   → bản web ghi vào assets/video của giao diện; bản nét hơn (để đăng Facebook, Zalo) nằm trong <thư mục tạm>/net
set -e
D=$(cd "$(dirname "$0")" && pwd); T=${1:?thiếu thư mục tạm}; WEB=$D/../themes/familydoctor/assets/video; MXH=$T/net; mkdir -p "$T" "$WEB" "$MXH"; cd "$D"
python3 -B nhac.py "$T/nhac.mid"
fluidsynth -ni -F "$T/tho.wav" -r 48000 -g 0.5 -C 0 -R 1 -o synth.reverb.room-size=0.55 -o synth.reverb.level=0.5 -o synth.reverb.damp=0.35 /usr/share/sounds/sf2/FluidR3_GM.sf2 "$T/nhac.mid" >/dev/null 2>&1
ffmpeg -y -v error -i "$T/tho.wav" -t 30 -af "highpass=f=40,loudnorm=I=-17:TP=-1.5:LRA=9,afade=t=in:d=0.05,afade=t=out:st=28.2:d=1.8" -ar 48000 -ac 2 "$T/nhac.wav"
MAU="-color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709"
for K in ngang doc; do
  for i in 0 1 2 3; do node dung.js $K phim "$T/$K$i.mkv" $((i*225)) $((i*225+225)) & done; wait
  for i in 0 1 2 3; do echo "file '$T/$K$i.mkv'"; done > "$T/$K.txt"
  VAO="-f concat -safe 0 -i $T/$K.txt -i $T/nhac.wav"
  ffmpeg -y -v error $VAO -c:v libx264 -preset slower -tune animation -profile:v high -level 4.0 -pix_fmt yuv420p -crf 31 -x264-params "aq-mode=3:aq-strength=0.7:keyint=300:min-keyint=30:ref=4" $MAU -c:a aac -b:a 80k -movflags +faststart -shortest "$WEB/gioi-thieu-$K.mp4" &
  ffmpeg -y -v error $VAO -c:v libx264 -preset medium -tune animation -profile:v high -level 4.0 -pix_fmt yuv420p -crf 18 $MAU -c:a aac -b:a 160k -movflags +faststart -shortest "$MXH/bacsi115-gioi-thieu-$K.mp4" &
  wait
  node dung.js $K anh "$T" 0 && ffmpeg -y -v error -i "$T/$K-00.00.png" -c:v libwebp -quality 82 -compression_level 6 "$WEB/gioi-thieu-$K.webp"
done
ls -la "$WEB" "$MXH"

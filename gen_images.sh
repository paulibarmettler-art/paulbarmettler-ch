#!/bin/zsh
cd ~/Developer/paulbarmettler-ch
mkdir -p assets-src
higgsfield product-photoshoot create --mode hero_banner \
  --prompt "Modern nutrition tracking app on smartphone, clean dark UI, Swiss design aesthetic, food journal interface" \
  --count 3 --aspect_ratio 16:9 --json > assets-src/hero.json 2>&1
higgsfield generate create gpt_image_2 \
  --prompt "Person using nutrition app while cooking healthy meal, warm kitchen lighting, authentic lifestyle shot" \
  --aspect_ratio 4:3 --resolution 2k --wait --json > assets-src/lifestyle.json 2>&1
for name in hero lifestyle; do
  i=1
  for url in $(grep -oE 'https://[^"\\ ]+\.(png|jpe?g|webp)' assets-src/$name.json | sort -u); do
    curl -sL "$url" -o "assets-src/${name}_${i}_raw"
    sips -Z 1920 -s format jpeg -s formatOptions 72 "assets-src/${name}_${i}_raw" --out "assets-src/${name}_${i}.jpg" >/dev/null 2>&1
    i=$((i+1)); [ $i -gt 3 ] && break
  done
done
ls -la assets-src/*.jpg
echo IMAGES_DONE

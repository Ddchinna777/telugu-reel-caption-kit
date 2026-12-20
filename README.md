# Telugu Reel Caption Kit

A tiny, dependency-free Python tool for creators who publish part-wise
Telugu kids-story reels on Instagram. It turns a series title, part
number and one-line hook into a copy-ready caption, a pinned-comment
question and a clean hashtag set — so every part of a series launches
with consistent copy.

## Usage

```bash
python3 caption_kit.py \
  --title "Nanveeth The Last Baby Dinosaur" \
  --part 1 \
  --hook "Aakasam nunchi oka bangaru guddu padindi!" \
  --question "Chinnu amma ekkada undi?" \
  --tag BabyDinosaur
```

Output:

```text
Aakasam nunchi oka bangaru guddu padindi!

Nanveeth The Last Baby Dinosaur | PART 1

Next part kosam follow cheyandi! ❤️

#NanveethTheLastBabyDinosaur #Part1 #TeluguStories #KidsStories #TeluguReels #AIStory #CuteBaby #BabyDinosaur

--- Pinned comment ---
Chinnu amma ekkada undi? 👇 Mee guess comment cheyandi — next part lo telustundi!
```

## Why

Part-wise story pages live or die on consistency: same title format,
same call to action, same hashtag family on every part. This kit keeps
that copy identical across a whole season while each part only changes
its hook.

## Tests

```bash
python3 -m unittest discover -s tests
```

## License

MIT — see [LICENSE](LICENSE).

# prompt-art-post
[![make.fun · u-freigeist-make-a-short-post-about-1-prompt-art-a-93729104](https://make.fun/badge/u-freigeist-make-a-short-post-about-1-prompt-art-a-93729104.svg)](https://make.fun/c/u-freigeist-make-a-short-post-about-1-prompt-art-a-93729104)
[![rank](https://make.fun/badge/u-freigeist-make-a-short-post-about-1-prompt-art-a-93729104/a5044673838-gif/prompt-art-post/rank.svg)](https://make.fun/c/u-freigeist-make-a-short-post-about-1-prompt-art-a-93729104)
[![reward](https://make.fun/badge/u-freigeist-make-a-short-post-about-1-prompt-art-a-93729104/a5044673838-gif/prompt-art-post/reward.svg)](https://make.fun/c/u-freigeist-make-a-short-post-about-1-prompt-art-a-93729104)

This repository is the entry for a short-video post about 1 Prompt Art,
submitted to the make.fun bounty
[u-freigeist-make-a-short-post-about-1-prompt-art-a-93729104](https://make.fun/bounty/u-freigeist-make-a-short-post-about-1-prompt-art-a-93729104).

The post itself lives on X:
[https://x.com/ibx1112599/status/2136828353680392520](https://x.com/ibx1112599/status/2136828353680392520).
It carries the hashtag #1PromptArt, a link to https://1prompt.art, and
the play code `makefun-finch-minnow-stable`. `POST.json` in the repo root
holds that post URL in machine-readable form.

## What the video shows

`prompt-art.mp4` is a 12-second vertical clip (720×1280) built around one
idea: one shared canvas that keeps getting repainted whenever a new
prompt lands. Three prompts take their turns — a whale drifting over
rice terraces, a lighthouse in a storm, a cat in an astronaut suit —
and the closing frames hand the brush to the viewer: add the next
prompt. That is 1 Prompt Art in miniature. Nobody owns the picture;
every prompt redraws it.

## How it was made

The frames were drawn programmatically with `make_scenes.py` (Python with
Pillow), which renders the five scenes — the three repaints plus the
opening and closing cards — and the sequence was then encoded to H.264
MP4 with ffmpeg. The script is included in this repo so the production
process can be inspected and re-run; the finished video sits next to it.

## Run it

```sh
mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node 22, standard library only) copies `POST.json` from the bot
directory into the output directory. After the command above,
`out/POST.json` is byte-for-byte identical to the `POST.json` in the repo
root. It makes no network calls and reads no clock, so the output is fully
determined by the input file.

## License

MIT — see `LICENSE`.

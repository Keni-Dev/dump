# Remotion trailers (optional, off by default)

Remotion is a tool that makes a video from code (React). A trailer made this way can be rendered again when the app changes.

**This track is off by default.** Use it only when the owner asks for a code-made trailer. For one trailer, a plain screen recording and a free editor is faster. See [solo production paths](solo-production-paths.md).

It needs a computer with Node. It does not work phone-only.

**All rows were checked on 2026-12-11. Recheck after 2027-06-11.** The Remotion pages were read through a page summariser, not in a browser. **No Remotion command was run. Remotion was never installed in the research or the tests.**

## Before anything: the licence, read today

Open both pages on the day and read them yourself. Do not rely on the summary below.

- [Remotion licence pricing](https://www.remotion.dev/docs/license/pricing.md)
- [Remotion licence FAQ](https://www.remotion.dev/docs/license/faq.md)

What they said on 2026-12-11:

- The free licence is "for individuals and companies of up to 3 people", with all features and unlimited commercial use.
- Making videos for your own product is allowed.
- What counts is the total number of people in the company. Contractors who help run Remotion count toward the limit. Four or more people need a paid company licence.

Tell the owner what the page says today, with the date. If the owner's company has grown, or contractors are involved, say "ask Remotion" and stop. This is not legal advice.

## Ask before installing

Nothing is installed without a yes. Say in one line: "This installs Remotion and its packages into the project with npm. It is free for you if the licence page still says so. Shall I?" Then wait.

The same goes for Remocn, a free add-on (MIT licence, [github.com/Remocn/remocn](https://github.com/Remocn/remocn)) that plans and builds Remotion videos. It is optional. Its own template post describes 30 frames a second. Do not install it unless the owner asks.

## Real app screens still apply

A code-made trailer shows real captures of the real app: screen recordings or screenshots placed in the composition. Do not rebuild a fake version of the app's screen in code. Do not invent a dashboard, a number or a review.

The words come from the script's `on_screen_text`. The lengths come from the script's `start` and `end`. Do not invent a duration.

## Render commands

These flags all exist with these names in Remotion's documentation ([CLI render](https://www.remotion.dev/docs/cli/render), checked on 2026-12-11). **Not run here.** Check which Remotion version the project has, and read the documentation for that version first.

Wide master (1920 x 1080):

```bash
npx remotion render src/index.ts LaunchTrailer out/launch-16x9.mp4 \
  --codec=h264 \
  --crf=18 \
  --x264-preset=slow \
  --pixel-format=yuv420p \
  --image-format=png \
  --color-space=bt709 \
  --audio-codec=aac \
  --audio-bitrate=320k \
  --width=1920 \
  --height=1080
```

Upright cut (1080 x 1920), from its own composition:

```bash
npx remotion render src/index.ts LaunchTrailerVertical out/launch-9x16.mp4 \
  --codec=h264 \
  --crf=18 \
  --x264-preset=slow \
  --pixel-format=yuv420p \
  --image-format=png \
  --color-space=bt709 \
  --audio-codec=aac \
  --audio-bitrate=320k \
  --width=1080 \
  --height=1920
```

A see-through overlay for use in an editor (ProRes 4444 with transparency):

```bash
npx remotion render src/index.ts UICalloutOverlay out/overlay-alpha.mov \
  --codec=prores \
  --prores-profile=4444 \
  --image-format=png \
  --pixel-format=yuva444p10le
```

`LaunchTrailer`, `LaunchTrailerVertical` and `UICalloutOverlay` are example names. Use the names in the owner's project.

What the documentation says about these flags:

- `--crf` cannot be used together with `--video-bitrate`.
- `--image-format` is `jpeg` unless set. `png` is slower and sharper. The commands above set it.
- `--color-space=bt709` must be passed. It becomes the default only in Remotion 5.0.
- The frame rate comes from the composition. A `--fps` flag exists but only from Remotion 4.0.424. Set the frame rate in the composition. There is no reason to render a trailer at 60.
- `--scale` multiplies the output size (2 turns 1920 x 1080 into 3840 x 2160). Use it only if the owner needs a sharper file for a large screen.
- The see-through overlay needs PNG frames, the `yuva444p10le` pixel format, a `.mov` file, and a composition with no solid background.

## A Remotion file is not a store file

A trailer render is for the owner's site or a launch page. It is not an App Store preview. If part of it is reused for a store, that is another track with its own export (recipe A or C in [the FFmpeg recipes](ffmpeg-recipes.md)) and its own check.

## Craft notes

From Remocn's own list of things to avoid (its README, checked on 2026-12-11). These are one project's taste, not rules: no glow halos, no gradient-filled text, no decorative all-capitals, one accent color, no panels all popping in at once, no animation cut off before it ends, no placeholder words, no random values, no invented dashboards, no invented props or durations.

## After rendering

Run the checker with `--track launch_trailer`. It gives advice only, because a trailer on the owner's own site has no platform file rule.

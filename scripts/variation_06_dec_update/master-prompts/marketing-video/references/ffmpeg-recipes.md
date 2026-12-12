# FFmpeg recipes

FFmpeg is a free command-line tool that converts video files on the owner's own computer. Nothing is uploaded.

These are the only FFmpeg commands this skill uses. Each one was checked in the research and then run again on small test clips on 2026-12-11 with FFmpeg 9.0.2 (the runs are in `scripts/test_check_video.py`). They were run on test patterns only, never on real app footage. After any recipe, run the checker on the result.

Do not write a new FFmpeg command from memory. If none of these fits, say so, and do that step in the editor.

Check FFmpeg is there with `ffmpeg -version`. Do not install it without asking the owner.

Change the input and output file names to the owner's. Keep output names in plain ASCII letters.

Which Apple recipe: if the edit has a sound track (even a silent one, as many editors add), use recipe A. If it has no sound track and the owner wants the silent one, use recipe B.

## Recipe A: Apple preview for current iPhones

Serves: Apple's 886 x 1920 size, 30 frames a second maximum, H.264 up to High profile level 4.0, target 10 to 12 Mbps, stereo AAC at 256 kbps ([Apple, App preview specifications](https://developer.apple.com/help/app-store-connect/reference/app-information/app-preview-specifications/), checked on 2026-12-11).

```bash
ffmpeg -i raw_iphone_capture.mov \
  -vf "scale=886:1920:force_original_aspect_ratio=decrease,pad=886:1920:(ow-iw)/2:(oh-ih)/2:black,fps=30" \
  -c:v libx264 -profile:v high -level:v 4.0 -pix_fmt yuv420p \
  -b:v 11M -maxrate 12M -bufsize 24M \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
  -c:a aac -b:a 256k -ar 48000 -ac 2 \
  -t 29.5 -movflags +faststart \
  app_preview_iphone_886x1920.mp4
```

What it does: fits the picture inside 886 x 1920 without stretching (adding thin black edges if the shape differs), drops to 30 frames a second, and stops at 29.5 seconds so the file stays under 30.

Notes:

- `-t 29.5` cuts anything after 29.5 seconds. The edit should already be the script's length. This is only a guard.
- `yuv420p` and the `bt709` lines are common practice. Apple's page states neither.
- If the input has no sound, the output has none. Apple does not say sound is required. Use recipe B if the owner wants a silent track.
- Test run: a 1170 x 2532, 60 frames a second input gave 886 x 1920, 30 frames a second, High profile, level 4.0, and passed the checker.

## Recipe B: Apple preview from a file with no sound, adding a silent stereo track

Serves: the same Apple specs. The silent track is **this skill's safe habit, not an Apple rule**.

```bash
ffmpeg -i raw_no_audio.mp4 -f lavfi -i anullsrc=channel_layout=stereo:sample_rate=48000 \
  -map 0:v -map 1:a -shortest \
  -vf "scale=886:1920,fps=30" \
  -c:v libx264 -profile:v high -level:v 4.0 -pix_fmt yuv420p -b:v 11M \
  -c:a aac -b:a 256k -movflags +faststart \
  app_preview_iphone_silent_aac.mp4
```

Notes:

- This one scales straight to 886 x 1920 with no black edges. Use it only when the input already has an iPhone screen's shape (a current iPhone's own recording does). For any other shape use recipe A.
- `-shortest` is needed. Without it the silent track never ends.
- It has no `-t` guard. The input must already be 30 seconds or less.
- Test run: output had one stereo AAC track at 48000 Hz and passed the checker.

## Recipe C: upright 1080 x 1920 master, loudness in one pass

Serves: Play Shorts (9:16, 1080 x 1920 recommended, [Google](https://support.google.com/googleplay/android-developer/answer/18611720), checked on 2026-12-11), and the common upright size for TikTok, Reels, YouTube Shorts and upright ads.

```bash
ffmpeg -i raw_vertical_edit.mov \
  -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" \
  -af "loudnorm=I=-14:TP=-1.5:LRA=7" \
  -c:v libx264 -profile:v high -crf 18 -preset slow -pix_fmt yuv420p \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
  -c:a aac -b:a 256k -ar 48000 -ac 2 \
  -movflags +faststart \
  vertical_master_en_us.mp4
```

Notes:

- The loudness numbers (-14, -1.5) are **common practice. No platform gives a number.**
- This is a **one-pass** loudness job. It gets close. The peak may not stay under the limit on every file. Measure with recipe D. For a tighter result use recipe E.
- The input should be an edit that is already upright 9:16, made in the editor with the app recording and the captions placed inside the frame. Then nothing is cropped.
- If the input is another shape, the recipe fills 1080 x 1920 and crops what does not fit. A raw iPhone screen recording is taller than 9:16, so its **top and bottom** are cut off (about a sixth of the height). A wide video loses its sides. Do the framing in the editor, not here.
- If the input has no sound, remove the `-af` line and the `-c:a` line.
- Test run: output was 1080 x 1920 and measured -14.0 LUFS.

## Recipe D: measure loudness and peak

```bash
ffmpeg -i vertical_master_en_us.mp4 -af "ebur128=peak=true" -f null -
```

It changes nothing. At the end it prints a summary with the overall loudness ("I:", in LUFS) and the true peak ("Peak:", in dBFS). The checker's `--loudness` option runs this and prints the two numbers as advice.

## Recipe E: loudness in two passes

Use when recipe D shows recipe C missed. Two commands.

Pass 1 measures and changes nothing:

```bash
ffmpeg -i raw_vertical_edit.mov -af "loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json" -f null -
```

It prints a small block with `input_i`, `input_tp`, `input_lra`, `input_thresh` and `target_offset`. Put those five numbers into pass 2:

```bash
ffmpeg -i raw_vertical_edit.mov \
  -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" \
  -af "loudnorm=I=-14:TP=-1.5:LRA=7:measured_I=INPUT_I:measured_TP=INPUT_TP:measured_LRA=INPUT_LRA:measured_thresh=INPUT_THRESH:offset=TARGET_OFFSET:linear=true" \
  -c:v libx264 -profile:v high -crf 18 -preset slow -pix_fmt yuv420p \
  -c:a aac -b:a 256k -ar 48000 -ac 2 \
  -movflags +faststart \
  vertical_master_two_pass.mp4
```

Replace each word in capitals with the number from pass 1.

Notes:

- Test run: both passes ran. On the short test tone the result was the same as one pass (-14.0 LUFS). How much it helps on real sound was not shown by the test.
- Measure again with recipe D afterwards.

## What is not here

- **Cutting, joining, captions and drawing a safe-area outline.** No command for these was tested. Do them in the editor.
- **A sideways 1920 x 1080 export.** Not tested. Export it from the editor.
- **ProRes.** Apple accepts ProRes 422 HQ, but no ProRes command was tested. Use H.264 (recipe A).

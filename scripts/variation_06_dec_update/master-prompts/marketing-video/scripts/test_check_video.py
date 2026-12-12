#!/usr/bin/env python3
"""Test for check_video.py, and a run of every FFmpeg recipe in the skill.

Part 1 makes small synthetic clips with ffmpeg in a temporary folder, runs the
checker on each, and confirms a good clip passes and each bad clip fails for
the right reason.

Part 2 runs each command from references/ffmpeg-recipes.md on a synthetic clip
and reads the result back with ffprobe.

Part 3 feeds made-up file facts straight into the checker for cases that are
too big or too awkward to build (a 600 MB file, a ProRes file).

Needs ffmpeg and ffprobe. Nothing is kept: the temporary folder is removed.

Run:
    python3 test_check_video.py
"""

import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKER = os.path.join(HERE, "check_video.py")
sys.path.insert(0, HERE)
import check_video  # noqa: E402


def ffmpeg(*args):
    done = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"] + list(args),
                          capture_output=True, text=True)
    return done.returncode, done.stderr


def make_clip(path, size="886x1920", fps=30, seconds=16, audio="stereo", extra=None):
    """Make a small test-pattern clip. audio is 'stereo', 'mono' or None."""
    args = ["-f", "lavfi", "-i", "testsrc2=size=%s:rate=%d" % (size, fps)]
    if audio:
        layout = "stereo" if audio == "stereo" else "mono"
        args += ["-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000"]
        args += ["-ac", "2" if layout == "stereo" else "1", "-c:a", "aac", "-b:a", "128k"]
    args += ["-t", str(seconds), "-c:v", "libx264", "-preset", "ultrafast",
             "-profile:v", "high", "-level:v", "4.0", "-pix_fmt", "yuv420p"]
    args += extra or []
    args.append(path)
    code, err = ffmpeg(*args)
    if code != 0:
        raise RuntimeError("could not make test clip %s: %s" % (path, err))


def run(*args):
    done = subprocess.run([sys.executable, CHECKER] + list(args), capture_output=True, text=True)
    return done.returncode, done.stdout


def probe(path):
    return check_video.facts_from(check_video.probe(path), path)


def expect(condition, label, failures):
    print(("ok    " if condition else "WRONG ") + label)
    if not condition:
        failures.append(label)


def fake(**changes):
    """Facts for a good Apple preview file, with some values changed."""
    facts = {"name": "preview.mp4", "ext": ".mp4", "has_video": True, "width": 886,
             "height": 1920, "fps": 30.0, "codec": "h264", "profile": "high", "level": 40,
             "pix_fmt": "yuv420p", "field_order": "progressive",
             "color": ("bt709", "bt709", "bt709"), "duration": 25.0,
             "size": 30 * check_video.MB, "mbps": 11.0,
             "audio": [{"codec": "aac", "channels": 2, "sample_rate": 48000}]}
    facts.update(changes)
    return facts


def statuses(results, status):
    return " | ".join(m for s, m, _ in results if s == status)


def part1_checker(tmp, failures):
    print("Part 1: the checker on synthetic clips")
    good = os.path.join(tmp, "good_preview.mp4")
    make_clip(good)
    code, out = run(good, "--track", "apple_preview", "--loudness")
    expect(code == 0, "good Apple preview: exit code 0", failures)
    expect("FAIL" not in out, "good Apple preview: no FAIL line", failures)
    expect("size 886x1920 is on Apple's list" in out, "good Apple preview: size passes", failures)
    expect("NOT TESTED" in out and "poster frame" in out, "good Apple preview: by-hand checks listed as not tested", failures)
    expect("common practice only" in out, "good Apple preview: loudness reported as advice", failures)
    expect("checked on 2026-12-11" in out, "good Apple preview: source and date shown", failures)

    bad = os.path.join(tmp, "bad_preview.mp4")
    make_clip(bad, size="1080x1920", fps=60, seconds=5, audio="mono",
              extra=["-level:v", "5.1"])
    code, out = run(bad, "--track", "apple_preview")
    expect(code == 1, "bad Apple preview: exit code 1", failures)
    for needle, label in [
        ("size is 1080x1920; Apple lists 886x1920", "wrong size fails"),
        ("Apple does not say what happens", "wrong size does not claim a rejection"),
        ("Apple lists 15 s minimum", "5 second clip fails"),
        ("Apple's maximum is 30", "60 fps fails"),
        ("Apple lists stereo", "mono sound fails"),
        ("level 4.0", "level above 4.0 fails"),
    ]:
        expect(needle in out, "bad Apple preview: " + label, failures)
    expect("rejected" not in out.lower(), "bad Apple preview: the word 'rejected' is never used", failures)

    code, out = run(bad, "--track", "apple_preview", "--device", "iphone_home")
    expect("size 1080x1920 is on Apple's list" in out, "1080x1920 passes the size check for Home button iPhones", failures)

    silent = os.path.join(tmp, "no_sound.mp4")
    make_clip(silent, audio=None)
    code, out = run(silent, "--track", "apple_preview")
    expect(code == 0 and "Apple does not say one is required" in out,
           "Apple preview with no sound: advice, not a failure", failures)

    long_clip = os.path.join(tmp, "too_long.mp4")
    make_clip(long_clip, size="222x480", fps=5, seconds=31)
    code, out = run(long_clip, "--track", "apple_preview")
    expect(code == 1 and "Apple lists 15 s minimum and 30 s maximum" in out, "31 second clip fails for Apple", failures)

    shorts = os.path.join(tmp, "play_short_en_us.mp4")
    make_clip(shorts, size="1080x1920", fps=30, seconds=11)
    code, out = run(shorts, "--track", "play_shorts")
    expect(code == 0 and "FAIL" not in out, "good Play Short: passes", failures)
    expect("frame rate and codec: Google's page states neither" in out, "good Play Short: frame rate marked not tested", failures)

    wide = os.path.join(tmp, "vidéo.mp4")
    make_clip(wide, size="1280x720", fps=30, seconds=5)
    code, out = run(wide, "--track", "play_shorts")
    expect(code == 1, "bad Play Short: exit code 1", failures)
    for needle, label in [
        ("not 9:16 upright", "sideways video fails"),
        ("Google allows 10 to 60 s", "5 second clip fails"),
        ("outside plain ASCII", "file name with an accent fails"),
    ]:
        expect(needle in out, "bad Play Short: " + label, failures)

    code, out = run(shorts, "--track", "paid_ad", "--platform", "meta")
    expect(code == 0 and "within the limit of 15 minutes" in out, "Meta ad file: length passes", failures)
    code, out = run(shorts, "--track", "paid_ad")
    expect(code == 0 and "no --platform given" in out, "paid ad with no platform: not tested, no failure", failures)
    code, out = run(shorts, "--track", "short_form_organic")
    expect(code == 0 and "were not confirmed" in out, "short-form: limits reported as not confirmed", failures)
    code, out = run(wide, "--track", "launch_trailer")
    expect(code == 0 and "no platform file rule" in out, "trailer: no rule, no failure", failures)
    code, out = run(shorts, "--track", "play_promo")
    expect(code == 0 and "YouTube settings" in out, "Play promo: YouTube settings listed for a person to check", failures)

    code, out = run(os.path.join(tmp, "missing.mp4"), "--track", "apple_preview")
    expect(code == 2 and "path does not exist" in out, "missing file: exit code 2", failures)
    code, out = run(good, "--track", "cinema")
    expect(code == 2, "unknown track: exit code 2", failures)
    code, out = run(good)
    expect(code == 2, "no track: exit code 2", failures)
    notvideo = os.path.join(tmp, "notes.mp4")
    with open(notvideo, "w") as f:
        f.write("this is not a video")
    code, out = run(notvideo, "--track", "apple_preview")
    expect(code == 2 and "ERROR" in out, "a file that is not a video: exit code 2", failures)


def part2_recipes(tmp, failures):
    print("")
    print("Part 2: every FFmpeg recipe in references/ffmpeg-recipes.md")
    # A raw capture like an iPhone screen recording: phone shape, 60 fps, with sound.
    raw = os.path.join(tmp, "raw_iphone_capture.mov")
    code, err = ffmpeg("-f", "lavfi", "-i", "testsrc2=size=1170x2532:rate=60",
                       "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=44100",
                       "-t", "16", "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p",
                       "-c:a", "aac", "-ac", "2", raw)
    expect(code == 0, "made a 1170x2532, 60 fps test capture with sound", failures)
    raw_silent = os.path.join(tmp, "raw_no_audio.mp4")
    code, err = ffmpeg("-f", "lavfi", "-i", "testsrc2=size=1170x2532:rate=60", "-t", "16",
                       "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p", raw_silent)
    expect(code == 0, "made a 1170x2532, 60 fps test capture with no sound", failures)

    # Recipe A
    out_a = os.path.join(tmp, "app_preview_iphone_886x1920.mp4")
    code, err = ffmpeg("-i", raw,
                       "-vf", "scale=886:1920:force_original_aspect_ratio=decrease,pad=886:1920:(ow-iw)/2:(oh-ih)/2:black,fps=30",
                       "-c:v", "libx264", "-profile:v", "high", "-level:v", "4.0", "-pix_fmt", "yuv420p",
                       "-b:v", "11M", "-maxrate", "12M", "-bufsize", "24M",
                       "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                       "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2",
                       "-t", "29.5", "-movflags", "+faststart", out_a)
    expect(code == 0, "recipe A (Apple export) runs", failures)
    if code == 0:
        f = probe(out_a)
        expect((f["width"], f["height"]) == (886, 1920) and abs(f["fps"] - 30) < 0.01
               and f["profile"] == "high" and f["level"] == 40,
               "recipe A gives 886x1920, 30 fps, High, level 4.0", failures)
        code, out = run(out_a, "--track", "apple_preview")
        expect(code == 0, "recipe A output passes the checker", failures)

    # Recipe B
    out_b = os.path.join(tmp, "app_preview_iphone_silent_aac.mp4")
    code, err = ffmpeg("-i", raw_silent, "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000",
                       "-map", "0:v", "-map", "1:a", "-shortest",
                       "-vf", "scale=886:1920,fps=30",
                       "-c:v", "libx264", "-profile:v", "high", "-level:v", "4.0", "-pix_fmt", "yuv420p", "-b:v", "11M",
                       "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", out_b)
    expect(code == 0, "recipe B (silent stereo track) runs", failures)
    if code == 0:
        f = probe(out_b)
        expect(len(f["audio"]) == 1 and f["audio"][0]["channels"] == 2 and f["audio"][0]["sample_rate"] == 48000,
               "recipe B gives one stereo AAC track at 48000 Hz", failures)
        code, out = run(out_b, "--track", "apple_preview")
        expect(code == 0, "recipe B output passes the checker", failures)

    # Recipe C
    out_c = os.path.join(tmp, "vertical_master_en_us.mp4")
    code, err = ffmpeg("-i", raw,
                       "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920",
                       "-af", "loudnorm=I=-14:TP=-1.5:LRA=7",
                       "-c:v", "libx264", "-profile:v", "high", "-crf", "18", "-preset", "slow", "-pix_fmt", "yuv420p",
                       "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                       "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2",
                       "-movflags", "+faststart", out_c)
    expect(code == 0, "recipe C (upright 1080x1920 master, one-pass loudness) runs", failures)
    if code == 0:
        f = probe(out_c)
        expect((f["width"], f["height"]) == (1080, 1920), "recipe C gives 1080x1920", failures)
        code, out = run(out_c, "--track", "play_shorts")
        expect(code == 0, "recipe C output passes the checker as a Play Short", failures)

    # Recipe D
    done = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", out_c, "-af", "ebur128=peak=true", "-f", "null", "-"],
                          capture_output=True, text=True)
    summary = done.stderr.rsplit("Summary:", 1)[-1]
    expect(done.returncode == 0 and "LUFS" in summary and "Peak:" in summary,
           "recipe D (measure loudness) prints loudness and true peak", failures)
    loud, peak = check_video.measure_loudness(out_c)
    print("      measured after recipe C: %s LUFS, true peak %s dBFS" % (loud, peak))

    # Recipe E, pass 1 and pass 2
    done = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", raw,
                           "-af", "loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json", "-f", "null", "-"],
                          capture_output=True, text=True)
    text = done.stderr
    start, end = text.rfind("{"), text.rfind("}")
    measured = {}
    try:
        measured = json.loads(text[start:end + 1])
    except ValueError:
        pass
    wanted = ["input_i", "input_tp", "input_lra", "input_thresh", "target_offset"]
    expect(done.returncode == 0 and all(k in measured for k in wanted),
           "recipe E pass 1 prints the five measured values", failures)
    if all(k in measured for k in wanted):
        out_e = os.path.join(tmp, "vertical_master_two_pass.mp4")
        af = ("loudnorm=I=-14:TP=-1.5:LRA=7:measured_I=%s:measured_TP=%s:measured_LRA=%s:"
              "measured_thresh=%s:offset=%s:linear=true"
              % (measured["input_i"], measured["input_tp"], measured["input_lra"],
                 measured["input_thresh"], measured["target_offset"]))
        code, err = ffmpeg("-i", raw,
                           "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920",
                           "-af", af,
                           "-c:v", "libx264", "-profile:v", "high", "-crf", "18", "-preset", "slow", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2",
                           "-movflags", "+faststart", out_e)
        expect(code == 0, "recipe E pass 2 (measured values fed back) runs", failures)
        if code == 0:
            loud, peak = check_video.measure_loudness(out_e)
            print("      measured after recipe E: %s LUFS, true peak %s dBFS" % (loud, peak))


def part3_made_up_facts(failures):
    print("")
    print("Part 3: made-up file facts")
    r = check_video.run_checks(fake(), "apple_preview")
    expect(not statuses(r, "FAIL"), "good facts: nothing fails", failures)
    r = check_video.run_checks(fake(size=600 * check_video.MB), "apple_preview")
    expect("Apple's maximum is 500 MB" in statuses(r, "FAIL"), "600 MB file fails for Apple", failures)
    r = check_video.run_checks(fake(codec="hevc", profile="main"), "apple_preview")
    expect("Apple lists H.264 or ProRes 422 HQ" in statuses(r, "FAIL"), "HEVC fails for Apple", failures)
    r = check_video.run_checks(fake(codec="prores", profile="hq", ext=".mov",
                                    audio=[{"codec": "pcm_s24le", "channels": 2, "sample_rate": 48000}]),
                               "apple_preview")
    expect(not statuses(r, "FAIL"), "ProRes 422 HQ in .mov with PCM sound passes", failures)
    r = check_video.run_checks(fake(codec="prores", profile="4444", ext=".mov"), "apple_preview")
    expect("ProRes 422 HQ only" in statuses(r, "FAIL"), "ProRes 4444 fails for Apple", failures)
    r = check_video.run_checks(fake(audio=[{"codec": "aac", "channels": 1, "sample_rate": 48000},
                                           {"codec": "aac", "channels": 1, "sample_rate": 48000}]),
                               "apple_preview")
    expect(not statuses(r, "FAIL"), "two 1-channel tracks count as stereo", failures)
    r = check_video.run_checks(fake(audio=[{"codec": "mp3", "channels": 2, "sample_rate": 22050}]),
                               "apple_preview")
    expect("Apple lists AAC" in statuses(r, "FAIL") and "44100 or 48000" in statuses(r, "FAIL"),
           "MP3 sound at 22050 Hz fails for Apple", failures)
    r = check_video.run_checks(fake(width=1200, height=1600), "apple_preview", device="ipad")
    expect(not statuses(r, "FAIL"), "1200x1600 passes for iPad", failures)
    r = check_video.run_checks(fake(width=1080, height=1920, size=1100 * check_video.MB, duration=30.0),
                               "play_shorts")
    expect("Google's maximum is 1 GB" in statuses(r, "FAIL"), "1.1 GB file fails for Play Shorts", failures)
    r = check_video.run_checks(fake(width=540, height=960, duration=30.0), "play_shorts")
    expect("Google's minimum is 720x1280" in statuses(r, "FAIL"), "540x960 fails for Play Shorts", failures)
    r = check_video.run_checks(fake(width=1080, height=1920, duration=700.0), "paid_ad", platform="tiktok")
    expect("the limit is 10 minutes" in statuses(r, "FAIL"), "an 11 minute TikTok ad fails", failures)
    r = check_video.run_checks(fake(width=1080, height=1920, duration=700.0), "paid_ad", platform="meta")
    expect(not statuses(r, "FAIL"), "an 11 minute Meta Reels ad does not fail", failures)
    r = check_video.run_checks(fake(has_video=False), "apple_preview")
    expect("no video stream" in statuses(r, "FAIL"), "a file with no video stream fails", failures)


def main():
    failures = []
    with tempfile.TemporaryDirectory() as tmp:
        part1_checker(tmp, failures)
        part2_recipes(tmp, failures)
    part3_made_up_facts(failures)
    print("")
    if failures:
        print("%d test(s) wrong" % len(failures))
        return 1
    print("all tests ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())

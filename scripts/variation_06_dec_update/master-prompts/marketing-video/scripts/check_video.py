#!/usr/bin/env python3
"""Check one finished video file against the limits of the place it is going.

Usage:
    python3 check_video.py <video file> --track <track> [--device <device>]
                           [--platform <platform>] [--loudness]

    --track     apple_preview, play_shorts, play_promo, short_form_organic,
                paid_ad or launch_trailer (the names used in the script file's
                target_tracks field)
    --device    apple_preview only. iphone (default), iphone_home, iphone_47,
                ipad, mac, tv or vision
    --platform  paid_ad only. meta or tiktok
    --loudness  also measure loudness with ffmpeg. This is advice only.
                No platform checked gives a loudness number.

Standard library only. It needs ffprobe (it comes with FFmpeg), and ffmpeg
itself for --loudness.

It reads facts from the file. It prints PASS, FAIL, ADVICE or NOT TESTED for
each check. A FAIL is always a limit the platform's own page states. ADVICE is
this skill's suggestion, or common practice, and never fails the file.
It cannot see where text sits or what the video shows. Those checks are
listed as NOT TESTED for a person to do.

Exit code: 0 when nothing failed, 1 when at least one check failed,
2 when it was called wrongly or the file could not be read.
"""

import json
import os
import re
import subprocess
import sys

MB = 1024 * 1024

APPLE_SRC = ("Apple, App preview specifications "
             "(developer.apple.com/help/app-store-connect/reference/app-information/"
             "app-preview-specifications/), checked on 2026-12-11")
SHORTS_SRC = ("Google, Getting Started with Google Play Shorts "
              "(support.google.com/googleplay/android-developer/answer/18611720), "
              "checked on 2026-12-11")
PROMO_SRC = ("Google, Play Console Help, preview assets "
             "(support.google.com/googleplay/android-developer/answer/9866151), "
             "checked on 2026-12-11")
META_SRC = ("Meta Ads Guide, Instagram Reels "
            "(facebook.com/business/ads-guide/update/video/instagram-reels), "
            "checked on 2026-12-11")
TIKTOK_SRC = ("TikTok Ads Help, in-feed ads "
              "(ads.tiktok.com/help/article/tiktok-auction-in-feed-ads), "
              "checked on 2026-12-11")
YT_SRC = ("YouTube Help (support.google.com/youtube/answer/15424877), "
          "checked on 2026-12-11")

# Re-read the platform's page when today is past this date, and always before
# a store submission.
RECHECK_AFTER = "2027-06-11"

# Apple: accepted width x height for each device group. A spec change is an
# edit to this table.
APPLE_SIZES = {
    "iphone": {"label": "iPhone 6.9, 6.5, 6.3 and 5.8 inch",
               "sizes": [(886, 1920), (1920, 886)]},
    "iphone_home": {"label": "iPhone 5.5 and 4 inch (Home button)",
                    "sizes": [(1080, 1920), (1920, 1080)]},
    "iphone_47": {"label": "iPhone 4.7 inch",
                  "sizes": [(750, 1334)]},
    "ipad": {"label": "iPad (13, 12.9, 11 and 10.5 inch take 1200x1600; "
                      "9.7 inch takes 900x1200)",
             "sizes": [(1200, 1600), (1600, 1200), (900, 1200), (1200, 900)]},
    "mac": {"label": "Mac (landscape only)", "sizes": [(1920, 1080)]},
    "tv": {"label": "Apple TV (landscape only)", "sizes": [(1920, 1080)]},
    "vision": {"label": "Apple Vision Pro (landscape only)", "sizes": [(3840, 2160)]},
}
APPLE = {
    "min_seconds": 15.0,
    "max_seconds": 30.0,
    "max_fps": 30.0,
    "max_bytes": 500 * MB,
    "h264_profiles": ["constrained baseline", "baseline", "main", "high"],
    "h264_max_level": 40,
    "h264_ext": [".mov", ".m4v", ".mp4"],
    "prores_ext": [".mov"],
    "sample_rates": [44100, 48000],
    "target_mbps": (10.0, 12.0),
}
PLAY_SHORTS = {
    "min_seconds": 10.0,
    "max_seconds": 60.0,
    "min_size": (720, 1280),
    "best_size": (1080, 1920),
    "max_bytes": 1024 * MB,
    "ext": [".mp4", ".mpg", ".mov"],
}
PAID_AD = {
    "meta": {"max_seconds": 15 * 60, "listed_size": (1440, 2560), "src": META_SRC},
    "tiktok": {"max_seconds": 10 * 60, "min_size": (540, 960), "src": TIKTOK_SRC},
}
YOUTUBE_SHORTS_MAX_SECONDS = 180.0

TRACKS = ["apple_preview", "play_shorts", "play_promo", "short_form_organic",
          "paid_ad", "launch_trailer"]

BY_HAND = {
    "apple_preview": [
        "only screen captures of the app: no hands, people or filmed devices (guideline 2.3.4)",
        "no price or terms in the video; purchases and subscriptions clearly indicated (2.3.7, 2.3.2)",
        "fictional account data; rights to all music and pictures (2.3.9); no other platform shown (2.3.10)",
        "the poster frame chosen in App Store Connect (the default is the frame at 5 seconds)",
        "an upload to App Store Connect: Apple does not document what happens to a file outside its limits",
    ],
    "play_shorts": [
        "text kept out of the top 15%, bottom 20% and 10% each side: look at the video",
        "no more than 3 flashes a second; no watermark, #Ad overlay, ranking claim, award badge or Apple cue",
        "the upload in Play Console (Store presence, Play Shorts), with the en-US locale",
    ],
    "play_promo": [
        "the YouTube settings: public or unlisted, ads and monetisation off, not age-restricted, embeddable",
        "the link is one single video link: no playlist, channel or time code",
        "the first 30 seconds tell the story with the sound off",
    ],
    "short_form_organic": [
        "captions inside the safe area: look at the video against each platform's own template",
        "the music licence covers each place the video is posted",
        "a label for generated people, voices or realistic scenes where the platform asks for one",
    ],
    "paid_ad": [
        "text and logos inside the platform's safe area: use the platform's own template",
        "the music licence covers paid ads on this platform",
        "a label or clear disclaimer for generated or heavily edited content where the platform asks for one",
        "the ad platform's own review: no upload was made by this script",
    ],
    "launch_trailer": [
        "text readable at phone width: look at the video on a phone",
        "the music licence covers each place the trailer is shown",
    ],
}


def probe(path):
    """Return ffprobe's facts about the file as a dict, or raise RuntimeError."""
    cmd = ["ffprobe", "-v", "error", "-print_format", "json",
           "-show_format", "-show_streams", path]
    try:
        done = subprocess.run(cmd, capture_output=True, text=True)
    except FileNotFoundError:
        raise RuntimeError("ffprobe was not found. Install FFmpeg, or do the checks by hand.")
    if done.returncode != 0:
        raise RuntimeError("ffprobe could not read the file: " + done.stderr.strip())
    return json.loads(done.stdout)


def fraction(text):
    """Turn '30000/1001' into 29.97. Return 0.0 when it cannot be read."""
    try:
        top, _, bottom = str(text).partition("/")
        return float(top) / float(bottom or 1)
    except (ValueError, ZeroDivisionError):
        return 0.0


def facts_from(data, path):
    """Pick the facts the checks need out of ffprobe's output."""
    streams = data.get("streams", [])
    video = [s for s in streams if s.get("codec_type") == "video"]
    audio = [s for s in streams if s.get("codec_type") == "audio"]
    fmt = data.get("format", {})
    v = video[0] if video else {}
    duration = float(fmt.get("duration") or v.get("duration") or 0)
    size = int(fmt.get("size") or 0)
    return {
        "name": os.path.basename(path),
        "ext": os.path.splitext(path)[1].lower(),
        "has_video": bool(video),
        "width": int(v.get("width") or 0),
        "height": int(v.get("height") or 0),
        "fps": fraction(v.get("avg_frame_rate") or v.get("r_frame_rate") or "0"),
        "codec": (v.get("codec_name") or "").lower(),
        "profile": (v.get("profile") or "").lower(),
        "level": int(v.get("level") or 0),
        "pix_fmt": v.get("pix_fmt") or "",
        "field_order": v.get("field_order") or "",
        "color": (v.get("color_primaries") or "", v.get("color_transfer") or "",
                  v.get("color_space") or ""),
        "duration": duration,
        "size": size,
        "mbps": (float(fmt.get("bit_rate") or 0) / 1e6),
        "audio": [{"codec": (a.get("codec_name") or "").lower(),
                   "channels": int(a.get("channels") or 0),
                   "sample_rate": int(a.get("sample_rate") or 0)} for a in audio],
    }


def check_apple(f, device, add):
    group = APPLE_SIZES[device]
    wanted = " or ".join("%dx%d" % s for s in group["sizes"])
    size = (f["width"], f["height"])
    if size in group["sizes"]:
        add("PASS", "size %dx%d is on Apple's list for %s" % (size + (group["label"],)), APPLE_SRC)
    else:
        add("FAIL", "size is %dx%d; Apple lists %s for %s. Apple does not say what "
            "happens to another size." % (size + (wanted, group["label"])), APPLE_SRC)

    d = f["duration"]
    if APPLE["min_seconds"] <= d <= APPLE["max_seconds"]:
        add("PASS", "length %.2f s is between 15 and 30 s" % d, APPLE_SRC)
    else:
        add("FAIL", "length is %.2f s; Apple lists 15 s minimum and 30 s maximum" % d, APPLE_SRC)

    if 0 < f["fps"] <= APPLE["max_fps"] + 0.01:
        add("PASS", "frame rate %.2f is 30 or less" % f["fps"], APPLE_SRC)
    else:
        add("FAIL", "frame rate is %.2f; Apple's maximum is 30" % f["fps"], APPLE_SRC)

    if f["codec"] == "h264":
        if f["profile"] in APPLE["h264_profiles"] and 0 < f["level"] <= APPLE["h264_max_level"]:
            add("PASS", "H.264, profile %s, level %.1f (up to High, level 4.0)"
                % (f["profile"].title(), f["level"] / 10.0), APPLE_SRC)
        else:
            add("FAIL", "H.264 profile is '%s' at level %.1f; Apple lists up to High "
                "profile, level 4.0" % (f["profile"] or "unknown", f["level"] / 10.0), APPLE_SRC)
        if f["ext"] in APPLE["h264_ext"]:
            add("PASS", "file type %s is allowed for H.264" % f["ext"], APPLE_SRC)
        else:
            add("FAIL", "file type is '%s'; Apple lists .mov, .m4v and .mp4 for H.264" % f["ext"], APPLE_SRC)
        low, high = APPLE["target_mbps"]
        if not (low * 0.8 <= f["mbps"] <= high * 1.1):
            add("ADVICE", "overall bit rate is %.1f Mbps; Apple's target is 10 to 12 Mbps. "
                "It is a target, not a limit." % f["mbps"], APPLE_SRC)
    elif f["codec"] == "prores":
        if f["profile"] == "hq":
            add("PASS", "ProRes 422 HQ", APPLE_SRC)
        else:
            add("FAIL", "ProRes profile is '%s'; Apple lists ProRes 422 HQ only" % f["profile"], APPLE_SRC)
        if f["ext"] in APPLE["prores_ext"]:
            add("PASS", "file type .mov is allowed for ProRes", APPLE_SRC)
        else:
            add("FAIL", "file type is '%s'; Apple lists .mov for ProRes" % f["ext"], APPLE_SRC)
    else:
        add("FAIL", "video codec is '%s'; Apple lists H.264 or ProRes 422 HQ" % (f["codec"] or "unknown"), APPLE_SRC)

    if f["field_order"] and f["field_order"] not in ("progressive", "unknown"):
        add("FAIL", "the video is interlaced (%s); Apple lists progressive video" % f["field_order"], APPLE_SRC)

    if f["size"] <= APPLE["max_bytes"]:
        add("PASS", "file size %.1f MB is 500 MB or less" % (f["size"] / MB), APPLE_SRC)
    else:
        add("FAIL", "file size is %.1f MB; Apple's maximum is 500 MB" % (f["size"] / MB), APPLE_SRC)

    audio = f["audio"]
    if not audio:
        add("ADVICE", "there is no sound track. Apple does not say one is required. "
            "Adding a silent stereo AAC track is this skill's safe habit, not an Apple rule.", "this skill")
    else:
        channels = sum(a["channels"] for a in audio)
        stereo = (len(audio) == 1 and channels == 2) or (len(audio) == 2 and all(a["channels"] == 1 for a in audio))
        if stereo:
            add("PASS", "sound is stereo", APPLE_SRC)
        else:
            add("FAIL", "sound has %d track(s) and %d channel(s); Apple lists stereo "
                "(one 2-channel track or two 1-channel tracks)" % (len(audio), channels), APPLE_SRC)
        codecs = sorted(set(a["codec"] for a in audio))
        allowed = all(c == "aac" or (f["codec"] == "prores" and c.startswith("pcm_")) for c in codecs)
        if allowed:
            add("PASS", "sound codec %s is allowed" % ", ".join(codecs), APPLE_SRC)
        else:
            add("FAIL", "sound codec is %s; Apple lists AAC (or PCM with ProRes)" % ", ".join(codecs), APPLE_SRC)
        rates = sorted(set(a["sample_rate"] for a in audio))
        if all(r in APPLE["sample_rates"] for r in rates):
            add("PASS", "sample rate %s Hz is allowed" % ", ".join(str(r) for r in rates), APPLE_SRC)
        else:
            add("FAIL", "sample rate is %s Hz; Apple lists 44100 or 48000"
                % ", ".join(str(r) for r in rates), APPLE_SRC)

    if f["pix_fmt"] and f["pix_fmt"] != "yuv420p" and f["codec"] == "h264":
        add("ADVICE", "pixel format is %s. yuv420p is common practice. Apple's page does not "
            "state a pixel format." % f["pix_fmt"], "this skill")


def check_play_shorts(f, add):
    w, h = f["width"], f["height"]
    if w * 16 == h * 9:
        add("PASS", "shape is 9:16 upright", SHORTS_SRC)
    else:
        add("FAIL", "size is %dx%d, which is not 9:16 upright; Google allows 9:16 only" % (w, h), SHORTS_SRC)
    mw, mh = PLAY_SHORTS["min_size"]
    if w >= mw and h >= mh:
        add("PASS", "size %dx%d is at least 720x1280" % (w, h), SHORTS_SRC)
    else:
        add("FAIL", "size is %dx%d; Google's minimum is 720x1280" % (w, h), SHORTS_SRC)
    if (w, h) != PLAY_SHORTS["best_size"]:
        add("ADVICE", "Google recommends 1080x1920", SHORTS_SRC)
    d = f["duration"]
    if PLAY_SHORTS["min_seconds"] <= d <= PLAY_SHORTS["max_seconds"]:
        add("PASS", "length %.2f s is between 10 and 60 s" % d, SHORTS_SRC)
    else:
        add("FAIL", "length is %.2f s; Google allows 10 to 60 s" % d, SHORTS_SRC)
    if f["size"] <= PLAY_SHORTS["max_bytes"]:
        add("PASS", "file size %.1f MB is 1 GB or less" % (f["size"] / MB), SHORTS_SRC)
    else:
        add("FAIL", "file size is %.1f MB; Google's maximum is 1 GB" % (f["size"] / MB), SHORTS_SRC)
    try:
        f["name"].encode("ascii")
        add("PASS", "the file name uses plain ASCII characters only", SHORTS_SRC)
    except UnicodeEncodeError:
        add("FAIL", "the file name has characters outside plain ASCII; Google asks for ASCII only", SHORTS_SRC)
    if f["ext"] in PLAY_SHORTS["ext"]:
        add("PASS", "file type %s is allowed" % f["ext"], SHORTS_SRC)
    else:
        add("FAIL", "file type is '%s'; Google lists MP4, MPG and MOV" % f["ext"], SHORTS_SRC)
    add("NOT TESTED", "frame rate and codec: Google's page states neither", SHORTS_SRC)


def check_play_promo(f, add):
    add("NOT TESTED", "Google states no size, length or file limit for the promo video. "
        "It is a YouTube link, so there is no file rule to check.", PROMO_SRC)
    if f["duration"] > 30:
        add("ADVICE", "length is %.0f s. Only the first 30 s play inside the listing, with "
            "the sound off, so the story should be complete by then." % f["duration"], PROMO_SRC)


def check_upright_advice(f, add):
    w, h = f["width"], f["height"]
    if w * 16 != h * 9:
        add("ADVICE", "size is %dx%d, which is not 9:16 upright" % (w, h), "this skill")
    elif (w, h) != (1080, 1920):
        add("ADVICE", "size is %dx%d; 1080x1920 is the usual upright size" % (w, h), "this skill")


def check_short_form(f, add):
    check_upright_advice(f, add)
    add("NOT TESTED", "TikTok's and Instagram's own limits for normal posts were not "
        "confirmed from their pages. Read each platform's page.", "this skill")
    if f["duration"] > YOUTUBE_SHORTS_MAX_SECONDS:
        add("ADVICE", "length is %.0f s. A YouTube Short can be up to 3 minutes, so this "
            "file is too long to be a Short." % f["duration"], YT_SRC)


def check_paid_ad(f, platform, add):
    check_upright_advice(f, add)
    if platform is None:
        add("NOT TESTED", "no --platform given, so no ad limit was checked. Use --platform meta or tiktok.", "this skill")
        return
    spec = PAID_AD[platform]
    d = f["duration"]
    if 0 < d <= spec["max_seconds"]:
        add("PASS", "length %.1f s is within the limit of %d minutes" % (d, spec["max_seconds"] // 60), spec["src"])
    else:
        add("FAIL", "length is %.1f s; the limit is %d minutes" % (d, spec["max_seconds"] // 60), spec["src"])
    if platform == "tiktok":
        mw, mh = spec["min_size"]
        if min(f["width"], f["height"]) >= mw and max(f["width"], f["height"]) >= mh:
            add("PASS", "size is at least 540x960", spec["src"])
        else:
            add("FAIL", "size is %dx%d; TikTok's minimum is 540x960" % (f["width"], f["height"]), spec["src"])
        add("NOT TESTED", "the length limit checked is for normal in-feed ads, not Spark Ads", spec["src"])
    if platform == "meta" and (f["width"], f["height"]) == (1080, 1920):
        add("ADVICE", "Meta's page lists 1440x2560 for 9:16; 1080x1920 is accepted", spec["src"])


def check_trailer(f, add):
    w, h = f["width"], f["height"]
    if w * 9 != h * 16 and w * 16 != h * 9:
        add("ADVICE", "size is %dx%d, which is neither 16:9 nor 9:16" % (w, h), "this skill")
    add("NOT TESTED", "a trailer for your own site has no platform file rule", "this skill")


def run_checks(f, track, device="iphone", platform=None):
    """Return a list of (status, message, source) for one file's facts."""
    results = []

    def add(status, message, source):
        results.append((status, message, source))

    if not f["has_video"]:
        add("FAIL", "the file has no video stream", "ffprobe")
        return results
    if track == "apple_preview":
        check_apple(f, device, add)
    elif track == "play_shorts":
        check_play_shorts(f, add)
    elif track == "play_promo":
        check_play_promo(f, add)
    elif track == "short_form_organic":
        check_short_form(f, add)
    elif track == "paid_ad":
        check_paid_ad(f, platform, add)
    elif track == "launch_trailer":
        check_trailer(f, add)
    for item in BY_HAND[track]:
        add("NOT TESTED", item, "by hand")
    return results


def measure_loudness(path):
    """Return (integrated LUFS, true peak dBFS) as text, or (None, None)."""
    cmd = ["ffmpeg", "-hide_banner", "-nostats", "-i", path,
           "-af", "ebur128=peak=true", "-f", "null", "-"]
    try:
        done = subprocess.run(cmd, capture_output=True, text=True)
    except FileNotFoundError:
        return None, None
    summary = done.stderr.rsplit("Summary:", 1)[-1] if "Summary:" in done.stderr else ""
    loud = re.search(r"I:\s+(-?[\d.]+|-inf)\s+LUFS", summary)
    peak = re.search(r"Peak:\s+(-?[\d.]+|-inf)\s+dBFS", summary)
    return (loud.group(1) if loud else None, peak.group(1) if peak else None)


def usage(message):
    print("ERROR " + message)
    print(__doc__.split("Standard library only.")[0].strip())
    return 2


def main(argv):
    args = list(argv)
    options = {"--track": None, "--device": "iphone", "--platform": None}
    loudness = False
    files = []
    while args:
        arg = args.pop(0)
        if arg in options:
            if not args:
                return usage("%s needs a value" % arg)
            options[arg] = args.pop(0)
        elif arg == "--loudness":
            loudness = True
        elif arg.startswith("--"):
            return usage("unknown option %s" % arg)
        else:
            files.append(arg)
    track, device, platform = options["--track"], options["--device"], options["--platform"]
    if len(files) != 1:
        return usage("give exactly one video file")
    if track not in TRACKS:
        return usage("--track must be one of: " + ", ".join(TRACKS))
    if device not in APPLE_SIZES:
        return usage("--device must be one of: " + ", ".join(APPLE_SIZES))
    if platform is not None and platform not in PAID_AD:
        return usage("--platform must be meta or tiktok")
    path = files[0]
    if not os.path.isfile(path):
        print("FAIL  path does not exist or is not a file: " + path)
        return 2
    try:
        facts = facts_from(probe(path), path)
    except (RuntimeError, ValueError) as err:
        print("ERROR " + str(err))
        return 2

    print("File:   " + path)
    print("Track:  " + track + (" (" + device + ")" if track == "apple_preview" else "")
          + (" (" + platform + ")" if platform else ""))
    print("Read:   %dx%d, %.2f s, %.2f fps, %s %s, %.1f MB, %d sound track(s)"
          % (facts["width"], facts["height"], facts["duration"], facts["fps"],
             facts["codec"], facts["profile"], facts["size"] / MB, len(facts["audio"])))
    print("")
    results = run_checks(facts, track, device, platform)

    if loudness:
        if not facts["audio"]:
            results.append(("NOT TESTED", "loudness: the file has no sound track", "ffmpeg ebur128"))
        else:
            loud, peak = measure_loudness(path)
            if loud is None:
                results.append(("NOT TESTED", "loudness could not be measured (is ffmpeg installed?)", "ffmpeg ebur128"))
            else:
                results.append(("ADVICE", "loudness is %s LUFS, true peak %s dBFS. About -14 LUFS "
                                "and a peak near -1 is common practice only. No platform checked "
                                "gives a number." % (loud, peak), "ffmpeg ebur128"))

    order = ["FAIL", "PASS", "ADVICE", "NOT TESTED"]
    for status in order:
        for s, message, source in results:
            if s == status:
                print("%-10s %s  [%s]" % (s, message, source))
    counts = dict((s, sum(1 for r in results if r[0] == s)) for s in order)
    print("")
    print("Result: %d failed, %d passed, %d advice, %d not tested."
          % (counts["FAIL"], counts["PASS"], counts["ADVICE"], counts["NOT TESTED"]))
    print("Every limit above was checked on 2026-12-11. Re-read the platform's page "
          "after %s, and always before a store submission." % RECHECK_AFTER)
    return 1 if counts["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

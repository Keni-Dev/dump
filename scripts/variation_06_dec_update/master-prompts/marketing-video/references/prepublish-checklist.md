# Pre-publish checklist

Go through this before the owner uploads or posts anything. Copy the lines for the track into `video-report.md` and mark each one **passed**, **failed**, **advice** or **not tested**. A check nobody ran is "not tested", never "passed". There is no score.

Each line says how it is checked:

- **script**: `scripts/check_video.py` reads it from the file
- **by eye**: a person watches the video
- **by hand**: a person checks a setting, a page or a licence
- **not testable here**: only the platform can tell (an upload, a review)

Each line also says what kind of line it is: **platform rule** (the platform's page says it; sources and dates are in [tracks and specs](tracks-and-specs.md) and the track's own file), **this skill's rule**, or **advice**.

## Every track

| # | Check | Kind | How |
|---|---|---|---|
| 1 | The script file was read and every beat has `screen_shows` and `truth_ref` | this skill's rule | by hand |
| 2 | Captions match `on_screen_text` word for word; spoken words match `voice_line` | this skill's rule | by eye |
| 3 | Every app screen is a real recording, with made-up sample data and no real person's name, email or photo | this skill's rule | by eye |
| 4 | No review, rating, user count, award or number that is not in the script's "Proof used" | this skill's rule | by eye |
| 5 | Watched muted, the video still tells the whole story | this skill's rule | by eye |
| 6 | `reference-log.md` exists, and each video in it is marked watched or "Could not watch" | this skill's rule | by hand |
| 7 | The music's licence for this place was read today, or the line says "licence not checked", or there is no music | this skill's rule | by hand |
| 8 | Anything generated is logged, and the label step is in the owner's list | platform rule where the platform asks | by hand |
| 9 | Nothing was installed, bought, signed up for or uploaded without the owner's yes | this skill's rule | by hand |
| 10 | Loudness measured | advice (common practice, no platform number) | script, with `--loudness` |
| 11 | Each spec used shows its source and "checked on" date, and old dates were re-read | this skill's rule | by hand |

## Apple preview

| # | Check | Kind | How |
|---|---|---|---|
| A1 | Size is on Apple's list for the device (886 x 1920 or 1920 x 886 for current iPhones) | platform rule | script |
| A2 | Length 15 to 30 seconds | platform rule | script |
| A3 | 30 frames a second or fewer | platform rule | script |
| A4 | H.264 up to High profile level 4.0 in `.mov`, `.m4v` or `.mp4`, or ProRes 422 HQ in `.mov` | platform rule | script |
| A5 | If there is sound: stereo, AAC, 44.1 or 48 kHz | platform rule | script |
| A6 | 500 MB or less | platform rule | script |
| A7 | No sound track at all | advice (Apple does not say one is required) | script |
| A8 | Only screen captures of the app: no hands, people, rooms or filmed devices | platform rule (2.3.4 and Apple's previews page) | by eye |
| A9 | No phone mockup or 3D device frame | this skill's rule (Apple's wording does not name them) | by eye |
| A10 | No price or terms line | platform rule (2.3.7) | by eye |
| A11 | When `has_in_app_purchases` is yes: the disclosure line is on screen and readable | platform rule (2.3.2) | by eye |
| A12 | Suits all ages: no violence, adult themes or swearing | platform rule (2.3.8) | by eye |
| A13 | No Android look, no other store's badge | platform rule (2.3.10) | by eye |
| A14 | Rights to all music and pictures | platform rule (2.3.9) | by hand |
| A15 | The poster frame is picked in App Store Connect (default: the frame at 5 seconds) | platform rule | by hand |
| A16 | Apple accepts the file | n/a | not testable here |

## Google Play promo video

| # | Check | Kind | How |
|---|---|---|---|
| P1 | The link is one YouTube video: no playlist, channel or time code | platform rule | by hand |
| P2 | The video is public or unlisted | platform rule | by hand |
| P3 | Ads and monetisation are off | platform rule | by hand |
| P4 | Not age-restricted, and embedding is allowed | platform rule | by hand |
| P5 | No black bars on an upright video | platform rule | by eye |
| P6 | The story is complete in the first 30 seconds, muted | advice (only the first 30 s play in the listing) | by eye |
| P7 | The real app appears early | advice from Google | by eye |

## Google Play Shorts

| # | Check | Kind | How |
|---|---|---|---|
| S1 | 9:16 upright, at least 720 x 1280 | platform rule | script |
| S2 | Length 10 to 60 seconds | platform rule | script |
| S3 | MP4, MPG or MOV; 1 GB or less; plain ASCII file name | platform rule | script |
| S4 | Text and logos clear of the top 15%, bottom 20% and 10% each side | platform rule | by eye |
| S5 | No more than 3 flashes a second | platform rule | by eye |
| S6 | No watermark, creator handle, #Ad overlay, ranking claim, award badge, Apple branding or iPhone screen | platform rule | by eye |
| S7 | English, en-US | platform rule | by hand |
| S8 | Any generated picture is clean: no glitches, odd motion or mismatched narration | platform rule | by eye |

## Short-form post

| # | Check | Kind | How |
|---|---|---|---|
| F1 | 9:16 upright, 1080 x 1920 | advice (common practice) | script |
| F2 | Captions inside this skill's own cautious box (clear of top 15%, bottom 35%, 10% each side) | this skill's own choice, not a platform rule | by eye |
| F3 | Checked against each platform's own template, or by a private test post | advice | by eye |
| F4 | On TikTok: music from the Commercial Music Library, the owner's own, or none | platform rule | by hand |
| F5 | The platform's length limit | not confirmed for TikTok and Instagram; YouTube Shorts up to 3 minutes | by hand |

## Paid ad

| # | Check | Kind | How |
|---|---|---|---|
| D1 | Meta Reels ad: text clear of the top 14%, bottom 35% and 6% each side | platform rule | by eye |
| D2 | TikTok ad: text inside TikTok's own downloaded template | platform rule (TikTok gives the template, no numbers) | by eye |
| D3 | Length within the platform's limit (Meta Reels ads 15 minutes; TikTok in-feed ads 10 minutes) | platform rule | script, with `--platform` |
| D4 | TikTok: at least 540 x 960 | platform rule | script |
| D5 | The music licence names paid ads on this platform | this skill's rule | by hand |
| D6 | Generated or heavily edited content carries the label or a clear disclaimer | platform rule on TikTok; not checked for Meta | by hand |
| D7 | No public figure's likeness, no false endorsement | platform rule on TikTok | by eye |
| D8 | The ad platform approves the ad | n/a | not testable here |

## Launch trailer

| # | Check | Kind | How |
|---|---|---|---|
| T1 | Text is readable on a phone | advice | by eye |
| T2 | Remotion was used only if the owner asked, the licence page was read today, and nothing was installed without a yes | this skill's rule | by hand |

## What nobody here can test

- An upload to App Store Connect, Play Console or an ad account. The rules here come from the platforms' pages. No file was ever sent.
- Where a platform's buttons really cover the video on a given phone. A private test post is the real check.
- Whether the video brings installs. Tell the owner how to test it and what to count.

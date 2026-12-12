# Watch real comparable videos (required)

Do this before producing any video. It is not optional. Skip it only for a reply that just asks the owner a question, or for a "check my finished file" request.

The point is to see how real videos of this kind handle the things this skill decides: where the text sits, how long a shot stays, what the sound does, how the first seconds open. The story is already fixed by the script.

## Steps

1. **Search the web** for three to five real videos of the same kind as the track:

   | Track | Look for |
   |---|---|
   | `apple_preview` | The preview videos on the live App Store pages of apps in the same category |
   | `play_promo`, `play_shorts` | The videos on the Google Play pages of comparable apps; the apps' own YouTube channels |
   | `launch_trailer` | Launch videos of tools like this one, on their sites, on Product Hunt, on YouTube |
   | `short_form_organic` | Posts by comparable apps on TikTok, Instagram Reels and YouTube Shorts |
   | `paid_ad` | The platform's public ad library for comparable apps, where there is one |

2. **Use a browser when the session has one.** A plain web search cannot play a video, and these sites often sit behind a sign-in. If this session has a browser tool (for example the browser pane in the Claude desktop app, or Claude in Chrome), open each video page there and watch it or step through it, taking a screenshot where that helps. The owner may already be signed in there. If a sign-in page appears, ask the owner to sign in on that page, then carry on. Never type a password, create an account or sign out.

3. **Record each one** in the log below. "Watched" means you saw the video's own frames, by playing it or stepping through it. A page title, a description, a thumbnail, a transcript or an article about the video is not watching.

4. **Say plainly when a video could not be watched.** Write: "Could not watch: <link>, <reason>." Reasons: sign-in wall, region block, the tool cannot play video, the page did not load. Do not describe a shot, a cut, a caption position or a sound you did not see or hear. Sound is its own case: a browser tool that shows frames but plays no sound has not heard the video. Write "sound not heard".

5. **If nothing can be watched** (no web search, no browser, or every video blocked): say so plainly, list what was tried, ask the owner for links or screen recordings, and mark the work "made without reference videos". Carry on with the parts that do not depend on it.

6. **Take one idea from each, never a copy.** An idea is a pattern: "captions sit in the upper third", "each screen stays about four seconds". Not their words, their layout, their music or their look.

7. **A reference is not evidence.** It shows what one app did. It does not show that the pattern brings installs. Write that line in the log.

8. **Save the log** as `reference-log.md` beside the video. The pre-publish checklist fails if it is missing.

9. **One search per track.** Two tracks means two searches and two logs, each in that track's own kind of place. App Store pages are not references for a Reels cut. Do not copy one track's log into the other.

An App Store or Google Play page with no video player on it is not a blocked video. Many apps have no preview. Write "no preview video on this page" and look at another app.

## The log

```markdown
# Reference log

Track: apple_preview
Date: 2026-12-11
How the videos were opened: browser pane (or: web search only, no playback)

These videos show what other apps did. They are not proof that a pattern works.

| # | Link | App | Where | Length | First 3 seconds | On-screen text | Sound | What was taken (one idea) | Watched? |
|---|---|---|---|---|---|---|---|---|---|
| 1 | https://... | ... | App Store page | 27 s | Opens on the main list, already filled | Short captions in the upper third | sound not heard | Captions above the app's own controls | watched in browser |
| 2 | https://... | ... | App Store page | not known | not seen | not seen | not heard | nothing | Could not watch: sign-in wall |

Summary: 1 watched, 1 could not be watched.
What was tried when a video could not be opened: ...
What the owner was asked for: ...
```

Count only watched videos toward the three to five. If fewer than three were watched, say how many, and ask the owner for links or recordings.

## The script's own reference list

The script file has a `reference_videos` list from the story work. Those were chosen for the story, and this session did not watch them. Open them again here if they help, and log them only as what this session saw.

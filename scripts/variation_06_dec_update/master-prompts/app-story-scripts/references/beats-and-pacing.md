# Beats and pacing

A **beat** is one step of the video: one thing shown, one thing said. A 25-second video has about four to six beats.

Everything in this file is craft: working habits of people who write scripts. None of it is proven to raise views or installs. Where a number appears, it is a starting point to be checked by the owner reading aloud with a timer.

## The first beat

- Show the real problem or the real result. Use a real screen, or plain text over a real screen.
- The on-screen text, the spoken line and the picture all say the same thing.
- Not allowed as beat one: a logo, a splash screen, a greeting ("Hey guys"), "Meet [App]", a question the video never answers.

This is a craft rule. No primary source shows a fixed second at which viewers leave, so do not give one as the reason. The reason is simpler: the viewer should know in the first beat what the video is about.

## The "but" and "therefore" test

Read the beats in order and name the link between each pair.

- **start**: the first beat.
- **but**: something gets in the way. "I wanted to track habits, **but** every app took five taps."
- **therefore**: something follows from the beat before. "**Therefore** I made logging one tap."

If the only honest link between two beats is "and then", the second beat is a list item, not a story step. Cut it, merge it, or move it. If a real "but" needs a problem the owner has not stated, ask the owner what the problem was. Do not invent one. With no answer, the context beat states only what the screen can show, and the line goes in "Open questions". Write the link in the `connector` column. The word itself need not appear on screen or in the voice line.

This test comes from writers' craft advice (Trey Parker and Matt Stone's writing-class talk; Randy Olson's "and, but, therefore"). It is used here as a test of the script's logic. It is not evidence that a video performs better.

## One demo, one object

Show one task done on one real item from start to end. One habit ticked. One invoice sent. Do not tour five features. Each extra feature needs its own truth table row and its own seconds.

## On-screen text

- Write it first. It is the script. The voice is a layer on top.
- Keep each card short enough to read on a phone in the time it is up. A starting point is about six words a card. That figure is a house habit with no source behind it. Check it by playing the timing on a phone and reading each card once at normal speed.
- When there is a voice, the card shows the key words, not the whole spoken sentence. Research on teaching materials found people learn less well when the same full sentences are spoken and shown together; the size of that effect is unsettled and it was not tested on adverts. Use it as a reason to keep cards short, not as a promise.
- Text names what the picture shows. If the text says "One tap", the tap is on screen at that moment.

## The silent read

Cover the voice column and read only `on_screen_text`, top to bottom. It must give:

1. the problem,
2. what the app does,
3. where to go (not needed for a store preview: the viewer is already on the store page).

If one is missing, fix the text. Do not rely on the voice.

## Word budget for spoken lines

Only when the owner wants a voice.

1. Count the words in each beat's voice line. Write the count in `words`.
2. Work out a starting budget: the beat's seconds times 2.0 to 2.5 words. That range is a slow, clear pace that leaves room for pauses. It is **not** "natural speech": recorded English conversation runs faster (Yuan, Liberman and Cieri 2006, a study of phone calls, checked 2026-12-11).
3. Write both in `words`, for example "9 words; estimate 8 to 10 for 4 s".
4. If a beat is over its estimate, cut words. Do not speed up the line.
5. **The estimate is replaced by a timed read.** Tell the owner: "Read each line aloud at the pace you would record it, with a timer. If a line runs past its beat, tell me and I will cut it." Put this in "Open questions" until it is done.

A beat with no voice has `voice_line: none` and `words: 0`.

## Times

- Each beat has a `start` and an `end` in seconds. Beats follow each other with no gap and no overlap.
- The last `end` equals `length_seconds` in the header.
- A beat needs long enough to read its text and see its action. If a beat is under about two seconds, check on a phone that it can be followed. That is a habit to test, not a rule.

## The call to action

One step, one place, true today. "Search Tally on the App Store." Not "like, follow and download". If the app is not on the store yet, the step is whatever the owner can honestly offer now, such as a waitlist page or following the account. Ask which. For a paid ad, match the ad's button. A store preview needs none.

## What goes in each column

| Column | Write |
|---|---|
| `screen_shows` | The real screen by name, its state, and any touch, cut or zoom. "Today screen, 3 habits, 'Read 10 pages' unticked. Finger taps the row. It ticks." Never empty. |
| `demo_data` | The sample data the screen needs so it can be recorded. Believable, fictional, no real person. |
| `sound_note` | Optional. A note such as "no music under this line" or "tap sound". Choosing music is the video skill's job. |

# The script check

The last pass before the script file is saved. It has two parts: this skill's own short check for spoken scripts, and the `no-ai-slop` skill when it is installed.

## What this check can and cannot say

- It can say: "These patterns were found. These were fixed."
- It cannot say the script "sounds human", "passes detection" or "will not read as machine-written". Tools that claim to detect machine writing guess. Do not make that claim in any output.
- It gives no score and no pass mark out of ten. Each line below is either found or not found.
- Lists of "banned words" go out of date and were measured on science papers, reviews and fiction, not on spoken app scripts. Use patterns, not a word count.

## Part 1: this skill's own check

Go through the finished script and look for each of these. Quote the line, then fix it.

| # | Pattern | Fix |
|---|---|---|
| 1 | The opener is "Meet [App]", "Introducing [App]" or "Say hello to [App]" | Open on the real problem or the real result |
| 2 | A tagline made of three adjectives ("Simple. Fast. Beautiful.") | Replace with the one thing the app does, shown |
| 3 | The hook is a greeting ("Hey guys", "Hi everyone") | Cut it. Start on the point. |
| 4 | Beats joined only by "and then" (check the `connector` column) | Cut, merge or reorder until each link is "but" or "therefore" |
| 5 | A claim with no number and no visible screen state ("makes habits effortless") | Show the screen that proves it, or cut the claim |
| 6 | A first-person line the owner never said | Cut it, or put it in "Open questions" for the owner to confirm |
| 7 | "Your ultimate / all-in-one / go-to companion", "takes it to the next level", "game changer" and lines like them that could describe any app | Say what this app does on this screen |
| 8 | A spoken line that is hard to say in one breath, or that nobody would say to a friend | Read it aloud. Shorten it or split it. |

Then two whole-script checks:

- **But / therefore.** Every row after the first has `but` or `therefore` in `connector`, and the link is real.
- **Silent read.** The on-screen text alone gives the problem, what the app does and where to go.

## Part 2: the `no-ai-slop` skill

That skill is a general writing editor. It knows patterns this check does not. It does not know beats, times or the truth table.

**When it is installed** (the session lists a skill called `no-ai-slop`, or the file `~/.claude/skills/no-ai-slop/SKILL.md` exists):

1. Run it in its detect mode on the spoken lines and the on-screen text. Do this however short the script is; a four-line script still gets the pass. It lists the patterns it finds and quotes each line.
2. Fix what it lists, with its edit mode or by hand.
3. Keep the beats, the times, the `truth_ref` values and the facts as they are. An edit must not add a claim.
4. Count the words again for every changed voice line and update `words`.
5. Run the silent read once more.

Do not copy that skill's text into the script file or into this skill. Point to it.

**When it is not installed:** say so in the reply ("the `no-ai-slop` skill is not installed here, so only the short spoken-script check was run") and use Part 1 alone.

## What to record

In the script file, under "Script check":

- which parts ran (Part 1 only, or Part 1 and `no-ai-slop`),
- each pattern found, with the line before and after,
- "none found" if that is the result.

Whether a line sounds like the owner can only be judged by the owner. Say so, and ask them to read the spoken lines aloud.

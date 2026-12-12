# Concepts and prompts

Used in steps 3 and 4. Facts were checked on 2026-12-08. The motif bans and the five directions are house rules, not standards.

## Before you write a concept

- The reference list from step 2 exists, or every concept is marked "no reference check".
- You know the product, the audience and the places the mark will show up.
- You have the brand color hex values from `brand-tokens.json`.

If `asset_strategy.md` or an emotional spec exists, read its archetype and tool choice. The archetype is a hint for tone (soft and rounded, bold and filled, restrained and typographic). It does not replace the five directions below.

## Five directions

Offer one concept for each direction, in words only. No images yet.

| # | Direction | What it is |
|---|---|---|
| 1 | Literal | One object the product is about, reduced to its simplest outline. |
| 2 | Metaphor | One object that stands for the result the user gets. |
| 3 | Abstract shape | A geometric form with no direct meaning, owned through use. |
| 4 | Initial as a drawn shape | The first letter built from simple shapes. It is drawn, not typed in a font, so no font licence is involved. |
| 5 | Negative space or combination | Two ideas in one shape, one of them in the empty space. |

For each concept write:

- one sentence that describes the shape so that someone could sketch it;
- why it fits this product;
- how it differs from the references, naming the cliché it avoids;
- "no reference check" if step 2 could not be run.

Recommend one and say why in a sentence. The owner picks.

## What research can and cannot tell you

Use these only to explain a choice. They are studies of logos shown to people in surveys and labs. None measured app icons or store results, so never promise an outcome.

| Finding | Source | Limit |
|---|---|---|
| Logos that show what the product does helped brands people did not know yet. The effect was weaker for known brands and reversed for product types people see negatively. | Luffarelli, Mukesh & Mahmood 2019, *Journal of Marketing Research* 56(5), doi.org/10.1177/0022243719845000, checked 2026-12-08 | Abstract only. Exact effect sizes are not confirmed, check before relying on them. |
| Round shapes suggest softness and comfort. Angular shapes suggest hardness and durability. | Jiang, Gorn, Galli & Chattopadhyay 2016, *Journal of Consumer Research* 42(5), doi.org/10.1093/jcr/ucv049, checked 2026-12-08 | Lab studies. |
| Asymmetrical logos feel more exciting. This helps brands with an exciting personality. | Luffarelli, Stamatogiannakis & Yang 2019, *Journal of Marketing Research* 56(1), doi.org/10.1177/0022243718820548, checked 2026-12-08 | Abstract only. |
| In a study of 195 logos, the well-recognised ones were natural and harmonious, and moderately elaborate. | Henderson & Cote 1998, *Journal of Marketing* 62(2), doi.org/10.1177/002224299806200202, checked 2026-12-08 | 1990s print logos. |
| A good app icon is scalable, recognisable, consistent with the app, unique, and has no words. Remove detail until the idea starts to break, then stop. | Michael Flarup, "Designing Better App Icons", Smashing Magazine, 2017-01-17, checked 2026-12-08 | Practitioner advice, not a study. |

Do not quote a conversion lift from an icon change. The "+18%" figure has no original study. Other published figures are vendor claims.

## The silhouette round

Make the first round in black on white only. Color hides weak shapes. A mark that works as a black silhouette will take any brand color later.

**Prompt template** (fill the brackets, paste into the image tool, ask for four variations):

```
A single flat logo mark for [product name], a [one-sentence description].
The mark is [the picked concept, one sentence describing the shape].
Solid black shape on a plain white background. One shape, centered, with clear empty space around it.
Flat vector style, even edges, no fine detail, no thin lines. It must stay readable at 16 pixels.
No text, no letters, no words.
No gradient, no shadow, no glow, no 3D, no bevel, no texture, no photo.
No rounded-square app icon frame, no border, no background shape.
Not a sparkle, not a glowing brain, not a 3D cube, not a swoosh, not a generic face, not a cluster of three objects.
Square image.
```

Change `No text, no letters, no words` only for direction 4, where the wording becomes: `The shape is the letter [X] built from simple geometric shapes. No other text.`

**Why each ban is there**

- No frame, corners, shadow or highlight: Apple and Android add their own mask and effects. Apple's guide says to give square layers and not to add highlights, drop shadows, bevels, blurs or glows (developer.apple.com/design/human-interface-guidelines/app-icons, checked 2026-12-08).
- No text: an app icon should not carry words (Flarup, above), and the default mark is a symbol.
- No 3D, gradient blob or generic face: kept from the old icon prompt in `master-prompts/v2/05_asset_production.md`.
- Sparkles, glowing brains, 3D cubes, swooshes: a house list of motifs that are very common in generated logos.

**After the owner brings back the four pictures**

1. Throw out any with a gradient, 3D look, a face, text, or more than one object.
2. Shrink the rest to 16, 24, 32 and 60 pixels. Drop any whose outline stops being distinct.
3. Put the rest next to the reference list. Drop any that looks like one of them.
4. If none is left, make another round of four. Change the description of the shape, not the list of bans.
5. The owner picks one. Save it in `source/` with the date, the tool, the model and the plan.

Generating four to eight and throwing out the generic ones is normal. Changing the prompt many times does not make the owner the author of the picture (see [lookalike-and-legal.md](lookalike-and-legal.md)), so the hand clean-up in step 5 matters.

## If the owner wants to explore on Recraft's free plan

Say the free-plan sentence from `SKILL.md` first. Mark every picture from that run "ideas only" in `source/ideas/`. When an idea is picked, write a fresh description of the shape in your own words and make the silhouette again in ChatGPT or Gemini. Do not trace, upload or redraw over the free-plan picture.

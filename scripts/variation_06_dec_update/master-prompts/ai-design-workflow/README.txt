UI and UX design workflow

Open index.html in a browser. It contains the complete guide, prompts, templates,
research reports and source register. No installation is needed to read it.
Source links need internet access.

Start here
1. Use Copy starter prompt, Select starter text, or Export prompts.
2. Paste Start here into a new conversation in your chosen AI or agent tool.
3. Supply an idea, a PRD or an existing interface to improve. Give the agent
   access to relevant kit files and any available product material.
4. Answer the focused questions and choose one task at the first checkpoint.
5. Inspect the online reference board and choose references. Compare screen families
   with the same content/states, then choose a direction before the full screen set.
6. Save the chosen design kit, reviewed ImageGen assets, structured records and
   prototype together. Reuse approved assets and settled decisions for narrow edits.

Idea mode builds a provisional brief with assumptions. PRD mode audits the
requirements and skips answered questions. Existing-interface mode inspects
accessible screenshots, links, prototypes or code, clarifies the improvement
goal and what must remain or may change, then proposes a task to improve.
A full PRD is not required to begin idea or audit mode.

The HTML guide reads, copies and exports the kit. The chosen AI or agent tool
runs the workflow. Copying a prompt does not give the agent the saved research.
Provide accessible paths, attach relevant files or paste the needed excerpts;
start with the files for the current task. Reuse the method across projects, and choose
task flows, references and visual direction for each project's context.

Important files
- index.html: self-contained human view.
- kit-prompts.json: canonical nine-prompt kit.
- guide-content.json: canonical guide chapters.
- project.template.json: deliberately unfilled project record.
- artifact-records.json: record shapes for evidence, tasks, states and decisions.
- tokens.example.json: illustrative typed tokens, not a product brand kit.
- results/: three detailed source-backed research reports.
- source-index.json: source IDs, URLs, context and limitations.
- claim-audit.json: corrections to assumptions in the supplied emotional prompts.
- outline.yaml and fields.yaml: approved research scope and field definitions.
- verification.json: checks actually performed and remaining gaps.
- examples/quakeresq-03-preference.json: a personal visual preference example,
  separate from the general workflow and illustrative tokens.

Editing and rebuilding
Edit the canonical JSON, then rebuild the HTML. Manual changes to the generated
index.html are overwritten on rebuilding.

From this folder, with Python 3 available:
  rtk proxy python3 validate_bundle.py
  rtk proxy python3 build_kit.py

Run assemble_sources.py only when intentionally rebuilding the source register.
A prompt-only edit does not require it.

These scripts use Python's standard library. The research skill's separate
field-coverage validator needs its own PyYAML dependency.

The notebook is a research-informed first version. It has not been evaluated
with the two friends or with a real product's users. Observe one practice run
with each friend, then revise explanations and checkpoints around where they
need help. Test the product separately with actual or likely users.

Version 1.2 refinement, 26 October 2026
Online visual reference selection, comparable HTML/screen studies, a saved chosen
design kit, and reviewed ImageGen asset production are explicit parts of new
visual work. Use public official references if paid access is unavailable. Keep
process labels outside product UI while preserving useful source/state meaning.
The existing source reports are unchanged. Previous browser/finish-review evidence
applies to v1.1; v1.2 copy and templates need a fresh rendered review.

Research master prompts
Read references/research-prompts/ROUTING.md. Six selected master prompts are
bundled unchanged, with source hashes, so the research route works after moving
the ZIP. Choose only modules needed for the current question. The original
master library is preserved and unrelated specialists are not required here.

Version 1.3 refinement, 30 October 2026
Design required state information into the interface instead of defaulting to
loose technical or cautionary subtitles. The prompts now require a state-
communication map, researched component treatments, honest freshness/permission/
receipt/completion distinctions, discoverable details and relevant state checks.
Keep consequential information visible and retain useful task instructions.
The historical research reports, master prompts, tokens and viewer layout remain
unchanged. Earlier browser and usability evidence is not a review of this copy.

Version 1.4 refinement, 15 November 2026
Use SKILL.md as the AI entry point; the copyable prompts and human guide share
its decisions. New references explain research-to-design transfer, product-type
branches, whole-component visual craft and bounded rendered verification.
Padding, spacing, hierarchy, font family/size/weight/line height and purposeful
icons are explicit review areas. HRIS lessons are examples, not universal style.
The original three research reports and six bundled master prompts are preserved.
Current targeted research is in references/refresh-sources-2026-11.json and
references/research-notes-2026-11.md. assemble_sources.py now includes that source
supplement. verification.json states which checks ran for this revision.
This folder is the skill source; adding SKILL.md does not install it into every
AI tool or make it automatically available in other workspaces.

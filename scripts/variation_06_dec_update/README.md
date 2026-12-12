# Main prompts

Copy the three folders `master-prompts/`, `research/` and `skills/` into your project’s `.agents/` folder. Keep them next to each other. When working in this source folder, the same paths start directly with `master-prompts/`, `research/` or `skills/`.

## Turn a Gemini report into a prompt

Save the report anywhere Claude Code can read. In the project where you copied the library, start with this message and replace the example report path:

```text
Read .agents/master-prompts/master-prompt-builder.md. My Gemini report is at
docs/research/onboarding.md. Use it to create or improve a reusable prompt.
Check what we already have and verify the claims that would change it.
```

The builder compares the report with your existing prompts and researches the gaps. It can keep a prompt as it is, revise one stage, or create a new prompt, chain or kit. When it proposes an upgrade, it saves a separate draft so you can compare the two.

To update the library you copy to **every** project, open this folder itself in Claude Code and use `master-prompts/master-prompt-builder.md`. Opening a client project edits only that project’s copy.

## Optional Claude Code shortcut

Naming the file works with the folder layout above. For a native `/master-prompt-builder` command on macOS, run these lines once from the client project root after copying the library. The second line creates a link in Claude Code’s project skills folder. If that name is already in use, inspect the existing entry first.

```sh
mkdir -p .claude/skills
test -e .claude/skills/master-prompt-builder || ln -s ../../.agents/skills/master-prompt-builder .claude/skills/master-prompt-builder
```

The builder opens the two research skills by path. They work with the regular folder copy. [Claude Code skill locations](https://code.claude.com/docs/en/skills)

## Take a draft to a working app

After copying the three folders, put your draft (an idea, notes or a PRD) in the project and start with this message:

```text
Read .agents/master-prompts/project-workflow/SKILL.md.
My draft is at draft.md. Take it from here.
```

It goes one stage at a time and stops for your approval after each: discovery, a design prototype in HTML with fonts, colors and logo, implementation prompts, the build, a quality check, then launch. It also handles an existing app you want to redesign, extend or change.

## Check a business idea in Claude Code

After copying the three folders, start with this message. Replace the last sentence with your idea or something you saw a customer do.

```text
Read .agents/master-prompts/business-idea-validation/SKILL.md.
Help me decide what is worth testing. Here is what I know so far.
Two repair shops copy paper job cards into a parts order every Friday.
```

The file request above works with the regular folder copy. For an optional native `/business-idea-validation` shortcut, run these lines from the client project root. The link points back to the copied skill. If the name already exists, inspect that entry first.

```sh
mkdir -p .claude/skills
ln -s ../../.agents/master-prompts/business-idea-validation .claude/skills/business-idea-validation
```

## Find an existing workflow

- [Master prompts](master-prompts/README.md) lists the standalone software prompts.
- [Skill map](master-prompts/SKILL-MAP.md) is the index of the whole library: where to start, the order a project goes through, which file to open for each kind of request, and which skill owns what. Open it first when you are not sure.
- [Project workflow](master-prompts/project-workflow/SKILL.md) takes a project from a draft to a working app, one approved stage at a time.
- [R&D](master-prompts/research-development/00_INDEX.md) helps investigate a product or engineering decision.
- [UI/UX design kit](research/ai-design-workflow/index.html) guides a design project from an idea, a specification or an existing interface.
- [Builder research](research/master-prompt-builder/README.md) records the sources and tests behind this workflow.

# Improving as-prose

Improve [.agents/skills/as-prose/SKILL.md](.agents/skills/as-prose/SKILL.md)
through the same loop as manual skill optimization: one persistent editor,
fresh test sessions, and human feedback. Setup and maintenance do not start an
optimization experiment.

## Sessions and inputs

- **Editor:** keep this session alive across trials and PR feedback. Retain the
  current goal, human feedback, [accepted learnings](learnings.md), and skill
  edits. Assess returned test output and `git diff` against those inputs; do
  not independently explore benchmark implementations or internal reviews.
- **Test session:** run each trial in a fresh, isolated subagent with a clean
  context (no shared editor history, goal, human feedback, or learning record)
  and write plus nested-subagent permissions so the skill can run its own
  independent reviewers. Pass only the fixed neutral prompt below and target
  paths under `projects/`. Only skill-file edits steer its output; internal
  reviewer conversations and scores stay inside the test session. If an agent
  harness does not support nested subagents, note that limitation or run the
  same neutral prompt in a fresh top-level session instead.

Start from the human feedback on an existing PR and its branch, or from a
human-described problem on a new `feat/as-prose-<improvement>` branch from `main`.
If the PR already has a human `clean` comment, go directly to acceptance.

## Editor loop

1. **Update the skill.** Address the current goal and feedback with reusable
   guidance. Consult accepted learning history and validate the skill package.
2. **Test in a fresh session.** Reset and clean target paths under `projects/`
   to a clean baseline before a fresh trial (`git checkout -- <targets>` and
   `git clean -fd -- <targets>`), stage your skill edits
   (`git add .agents/skills/as-prose/`), and note `git rev-parse HEAD`. Spawn a
   fresh clean-context subagent using only the fixed neutral prompt below and
   the target path(s) under `projects/`. Run multi-project trials sequentially,
   one project per fresh subagent, rather than concurrently.
3. **Verify scope and evaluate.** When the subagent returns, verify `HEAD` is
   unchanged and `git status --short` shows no unstaged or untracked changes
   outside the requested `projects/` targets. Out-of-scope edits or unexpected
   commits fail the trial and must be reported without silently discarding
   them. Inspect `git diff projects/` (and any untracked files) alongside the
   returned summary. Decide whether the current issue is resolved using the
   goal, human feedback, and accepted learnings; report evidence and gaps. A
   completed run only means the trial finished. If the issue persists, reset
   and clean `projects/` (`git checkout -- projects/` and
   `git clean -fd -- projects/`), revise the skill, stage
   `.agents/skills/as-prose/`, and run a new fresh subagent. Never hand-edit
   project output or coach the next test with extra instructions. Report
   operational blockers instead of inventing a pass.
4. **Publish when satisfied.** Reset and clean `projects/` to a clean baseline
   (`git checkout -- projects/` and `git clean -fd -- projects/`), stage your
   final skill edits, and run fresh test sessions sequentially across every
   project directory under `projects/` (one fresh subagent per project,
   verifying `HEAD` and scope after each). Commit skill changes and generated
   project edits separately with conventional, atomic commits; push as work
   progresses. Open or update a **draft PR** containing the goal, direct
   `projects/` diffs, validation evidence, limitations, and feedback links.
5. **Wait for human feedback.** Return the PR URL and await its human comments.
   Feed new feedback into this same editor session and repeat from step 1 on the
   same branch. Do not start a new editor session or discard the current goal.
   A human `clean` ends this loop.

## Acceptance and learning

- Only a human's explicit `clean` accepts the reviewed revision. Bot comments,
  approval states, and agent scores are not substitutes.
- After `clean`, carry forward only skill changes and accepted feedback directly
  on `main`. Append dated lessons, evidence links, and regression checks to root
  `learnings.md`. Never edit, delete, reorder, or rewrite existing notes; append
  corrections or superseding decisions with references to the earlier notes.
- Validate, commit atomically, and push. This follow-up may change only
  `.agents/skills/as-prose/` and root `learnings.md`; never carry over benchmark
  edits. Keep changes tied to accepted feedback.
- **Never merge the PR.** After `clean`, leave the original PR and branch
  untouched: no commits, edits, comments, closing, or merging. Record follow-up
  details in `learnings.md`. New experiments start from the updated `main`.

## Fixed runner prompt

Pass only this prompt (with `<targets>` replaced by the target project path(s)
under `projects/`) to each fresh test subagent:

```text
You are the isolated as-prose test runner, not the skill editor.
Use .agents/skills/as-prose/SKILL.md on these paths, in place:
<targets>
Follow runner-checks.md. Do not edit skill files, start the editor loop,
commit, push, or change PRs. Do not read learnings.md or human PR feedback.
Return the generated result and verification summary for the editor to
evaluate. Keep internal reviewer conversations and scores in this session.
```

The editor decides local pass/revise; only human `clean` decides acceptance.
Project verification is defined in [runner-checks.md](runner-checks.md).
Preserve unrelated work and keep `SOURCES.json`, `NOTICE`, and `LICENSE` intact.
Do not weaken checks, force-push, or fix unrelated benchmark bugs.

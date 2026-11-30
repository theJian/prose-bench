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

Record the commit containing the original project inputs as `baseline` when
the experiment starts. For an existing PR, recover the recorded SHA or identify
the starting commit before its first generated project edits. Use that same
SHA for every trial, including later PR feedback rounds.

1. **Define success and update the skill.** Before editing, write down what a
   reader should be able to do and where the previous output fell short. Use
   the human feedback and PR diff when they demonstrate the problem. Otherwise
   run the current skill on the same target using steps 2 and 3 for a comparison.
   Keep the criterion in the editor session. Consult accepted learnings, edit
   the skill with reusable guidance, and validate the package.
2. **Test in a fresh session.** Preserve unrelated work, using a separate
   worktree if needed. Restore the target's tracked files from the pinned
   commit (`git restore --source="$baseline" --worktree -- <target>`) and
   remove leftover files created by earlier trials, including generated files
   that became untracked during restoration. Stage only the skill edits
   (`git add .agents/skills/as-prose/`) and verify the skill has no unstaged
   or untracked files. Record `git rev-parse HEAD`, `git write-tree` (the
   staged file tree), and any existing changes outside the target. Give each
   fresh runner only the fixed prompt and its target. Run projects sequentially,
   one project per fresh subagent.
3. **Verify scope and evaluate.** After each runner, check that HEAD and the
   staged tree still match the recorded values, and that the runner left all
   paths outside its target as it found them, including earlier runners'
   output. Report unexpected changes as a failed trial and preserve the evidence.
   Read `git diff "$baseline" -- <target>`, inspect any untracked output, and
   compare the result with the previous output, the reader criterion, and
   accepted regression checks. Report evidence, gaps, and operational blockers.
   If the issue persists, revise the skill and repeat from the same inputs.
   Never hand-edit generated output or coach a runner.
4. **Publish when satisfied.** Repeat steps 2 and 3 for every project under
   `projects/` with the final skill. Commit skill changes and generated project
   edits separately with conventional, atomic commits and push as work progresses.
   Open or update a **draft PR** with the goal, baseline SHA, direct project
   diffs, validation evidence, limitations, and feedback links.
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

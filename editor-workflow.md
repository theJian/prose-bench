# Improving as-prose

Start with a reader problem a human wants to solve with
[as-prose](.agents/skills/as-prose/SKILL.md). Work in a linked Git worktree
on a separate branch throughout the experiment.
Keep the same editor session through trials and human review.

## Editor loop

Describe what the reader should be able to understand or do. Use human
feedback, a previous diff, or a comparison run to identify where the current
skill falls short. Read the [accepted lessons](learnings.md) before revising it.

Try each revision in a fresh runner. Review its diff and any new files against
the reader problem and the accepted lessons. If the problem persists, revise
the skill and try again. Never hand-edit the output, independently explore
benchmark implementations, or read internal reviews.

## Rules for every trial

- **Original project files.** Run `scripts/prepare-trial <project>` to reset the project to `main`, discarding local changes.
- **Independent runner.** Test one project at a time, each in a fresh session
  with write access to its target and support for the skill’s nested reviewers.
  Send only the fixed prompt below. Keep editor history, the goal, human
  feedback, and accepted lessons out of the runner’s context. If nested
  reviewers are unavailable, use a fresh top-level session or report the limitation.

Preserve `SOURCES.json`, `NOTICE`, and `LICENSE`. Do not weaken checks,
force-push, or fix unrelated benchmark bugs.

## Human review and acceptance

For human review, present the output of the final skill revision for every
project under `projects/` in a draft PR. Share its URL. Use the reviewer’s
feedback to guide the next revision.

Judge the output in the source or diff as a human reader sees it. Compare
with the original where practical. Check whether the comments and declarations
give an accurate picture of how the module and its public operations work
before opening their bodies. Look for places where layout makes information
hard to find, where the reader has to reread, and where they still have to
trace code line by line to establish basic behavior. A subagent's assessment
can identify candidate problems for human review.

Only a human’s explicit `clean` accepts the revision they reviewed. Once that
revision is accepted, leave its PR and branch untouched. Never merge the PR.
On `main`, apply the accepted skill changes and record the lesson in
[learnings.md](learnings.md). Verify that the diff contains only those changes,
then commit atomically and push.

## Fixed runner prompt

Replace `<project>` with the assigned project path under `projects/`.

```text
Use .agents/skills/as-prose/SKILL.md to improve readability in <project>.
Edit only files in that project. Leave your changes unstaged and uncommitted.
```

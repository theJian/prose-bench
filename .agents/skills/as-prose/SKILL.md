---
name: as-prose
description: Make code understandable to new readers through clear names, module overviews, and public API documentation. Use when improving code readability or documenting what modules do, how they fit together, and which interfaces to use.
---

Help a reviewer decide whether the file is relevant, follow the work that crosses
its boundaries, and choose where to inspect next. A good comment lets the
reviewer skip routine bodies with confidence.

## Shape the explanation

Read the implementation, public declarations, relevant callers, and tests before writing. Build the explanation from those sources rather than polishing existing comments sentence by sentence. Preserve behavior and public interfaces unless changes are authorized. Existing prose may be replaced, relocated, or removed when it does not help the reader.

Give information a useful home:

- **Names and structure** expose ordinary mechanics. Prefer a small naming or control-flow improvement when it removes the need for explanation. Preserve meaningful distinctions; add helpers only when they reduce the reader's work.
- **Module overview** gives purpose, a map of the public interface, and the main collaboration or data flow.
- **Public API comments** give operation-specific contracts: consequential inputs, outputs, units, side effects, errors, and lifecycle rules that signatures leave unclear.
- **Implementation comments** explain non-obvious reasons, domain constraints, or trade-offs beside the relevant code. Do not narrate ordinary control flow.

For each detail, ask what a reviewer would have to open or infer without it.
Keep details that save a useful lookup or change how someone calls, interprets,
or safely changes the code. For an API, lead with the result or effect, then
cover the obligations and exceptions the declaration leaves unclear. Verify
claims about defaults, completion, and failure against the actual paths.

## Write the module overview

Every module implementing application or library runtime behavior needs a leading doc comment or docstring, placed according to language conventions and required headers. Tests, type-only declarations, re-export-only files, static configuration, and data-only files do not need ceremonial overviews; document useful constraints locally.

Write as much as the reviewer's task needs. A single responsibility sentence
can be the whole overview of a small file. The questions below guide what to
inspect when preparing the overview. Include the answers that help a reader
understand this module.

- **Where does it fit?** Lead with the responsibility and make it specific
  enough to distinguish from adjacent modules. Name the collaborator or entry
  point a reviewer would open for delegated work.
- **How does work move?** Trace a representative call or event from its
  trigger through the owners of the work and state to whoever uses the
  result. At each handoff, check what crosses the boundary and what the
  receiver assumes about it. Show the relationships that matter to the
  reviewer. Keep routine steps with the code that performs them.
- **What can I use?** Make exported names and public methods easy to find
  and explain what each distinct capability does. A small interface fits in
  a sentence. Group larger interfaces by what a caller needs to do and put
  specialized contracts beside their operations.
- **When does the usual flow change?** Surface shared assumptions and
  consequential failure or overlap behavior where they affect review.
  Put operation-specific details beside the relevant operation and link
  readers there when they would otherwise miss the detail.

### Choose prose, code, or structure deliberately

- Lead with the idea; keep each paragraph about one relationship. Use concrete subjects and familiar verbs. Expand domain terms when their meaning is needed to use the interface.
- Keep a simple relationship in a sentence. Use a compact flow with named
  steps and values when it makes several handoffs easier to follow. Use a
  list or table when the reader is choosing among independent operations.
- Use code for sequences and shapes. A few real calls often explain an interaction faster than a paragraph describing those calls. Choose the main workflow rather than letting an unusual case dominate the introduction; put a specialized example beside its API.
- Show the format at the boundary where the reader encounters it. When a file, message, or command output has a structure the reader needs to recognize or reproduce, show a few representative lines in a literal block. Verify the sample against the parser or producer. Make significant whitespace and separators clear, and label any notation used to make invisible characters visible.
- Keep examples internally consistent, with real names and essential setup. Identify supplied inputs and external collaborators; do not make illustrative placeholders look like available exports. Verify examples against signatures, result discriminators, required headers, and cursor conventions. State units when they affect use.
- Use native inline code, language-labelled fenced blocks or equivalent literal blocks, blank lines, and ordinary indentation. Do not flatten multi-field shapes or several calls into wrapping prose. Use supported documentation tags only when their actual meaning helps scope, navigation, or tooling.
- Check both the source comment and how its documentation is displayed. Formatting success does not establish readability. Avoid maintaining an external guide that repeats a module contract merely to make it easier to read.

## Review and revision

Use a coordinator and two separate roles: an independent reviewer assesses; an implementation agent edits. Keep these roles separate. The implementation agent may continue across rounds; every review round uses a fresh reviewer. The coordinator owns scope, evidence, and verification and must not award its own final score.

### Prepare

Read repository instructions and working-tree status. Identify target modules, relevant callers, permitted edits, and appropriate checks. Preserve existing work and limit edits to the requested scope and directly affected docs/tests. Ask for a target only when it cannot be inferred.

### Iterate

1. **Review independently.** Read [references/reviewer.md](references/reviewer.md). Spawn a fresh, read-only reviewer subagent in a clean context with no shared conversation history. Send the brief from that reference, actual target paths, and scope constraints only. Withhold conversation history, this workflow, earlier feedback or scores, suspected problems, proposed fixes, and the target score.
2. **Delegate improvements.** If findings remain, give a different agent the findings, target paths, scope constraints, and the explanation guidance above. It verifies findings against source, makes proportionate improvements, and reports changes, checks, and rejected findings with reasons. The reviewer remains read-only.
3. **Verify the artifacts.** Inspect the diff and retain unresolved findings in the coordinator's record. For comment-only changes, verify executable code is unchanged and check syntax/format as appropriate. Check examples and documented producer/consumer handoffs against declared public types, not only runtime values; try a minimal caller when compatibility is unclear. For refactors, run relevant tests and required repository checks. Resolve failures before re-review; never weaken tests to conceal regressions.
4. **Re-review.** Repeat with a fresh reviewer using the same brief and rubric. Prior findings stay open until resolved or rejected with evidence; a later review's silence does not close them.

Finish when an independent review gives 10/10 overall and in every dimension, no material findings remain unresolved, and relevant checks pass. A 10 means no material improvement is needed under the rubric, not theoretical perfection. If a lower score has no actionable basis, ask that reviewer to clarify without suggesting a higher score. Do not seek favorable ratings by changing the rubric or repeating reviews without substantive revisions.

Continue while meaningful progress is possible. If delegation or required validation is unavailable, or rounds repeat incompatible preferences without progress, report the actual result and remaining issues. Respect cancellation, budgets, and authorization boundaries; this workflow does not authorize publishing, committing, or unrelated changes.

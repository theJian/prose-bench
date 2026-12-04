---
name: as-prose
description: Use when documenting modules and public APIs to explain their purpose, behavior, and key mechanisms.
---

Write comments for people reading the source or a diff. Read the implementation, declarations, relevant callers, and tests. Preserve behavior and public interfaces unless changes are authorized.

## What each comment does

- **Module overview.** Use the language's module documentation convention. Explain what problem the module solves and name its public entry points. Where components interact, name who passes what to whom and who owns shared state. One sentence can suffice when it establishes the module's role and how callers enter it.
- **Public API.** Use a doc comment or docstring by the declaration. Lead with what the operation accomplishes. Clarify what callers supply, receive, or change when the signature leaves it unclear. Explain the governing principle when the interface and result alone leave a question about why that result follows.
- **Inline comments.** Put a reason, invariant, or constraint beside the decision it explains. Let the code express routine mechanics.

For Javadoc, document every declared parameter with `@param`, including ignored parameters. Use `@return` for a non-void result and `@throws` for declared exceptions. For other formats, use the project’s established sections or tags where present. Plain prose is sufficient when the project has no such convention.

## Match depth to the reader's question

Use a single phrase for the overall effect of routine transformations. For example, this is the complete public comment for a routine import:

> Write the normalized, supported records from `source` to `destination`.
> Replaces the destination and reports the number imported.

For a representation change, state what the output preserves as a whole. “Encodes a normalized subset of the input” tells readers that some values change or disappear. Give this outcome once. Use the rest of the comment to cover the interface or a distinct effect such as a write or a report. State exact rules for a documented guarantee, such as a wire format that producers and consumers must share.

For an algorithm, handoff, or stateful interaction that needs more explanation, identify the stages and explain what passes between them, what changes state, or why a key decision produces the result. For example, an upload queue may need to explain how saving enqueues work, how a worker batches it, and why a retry can send a batch again. Use a flow diagram to show the handoff or a worked example to show what happens on retry. Separate the contract, principle, and any example into distinct paragraphs when each needs explanation.

Introduce each concept before relying on it. At a handoff, name what one stage produces and how the next uses it. When an algorithm builds a structure and then reads it, explain how the finished structure gives the result before discussing how construction choices affect that result. Explain edge cases by applying the same rule when possible.

## Format for human readers

Use paragraphs for distinct ideas, lists for parallel items, and backticks for identifiers in prose, including parameters, variables, functions, and types. Label the steps and handoffs in diagrams. Introduce a shared format in its module overview and put literal samples on separate indented or fenced lines, preserving meaningful whitespace and line breaks. Say what a sample represents before explaining its notation. For a row where a space is both a symbol and a separator, mark the row boundaries and explain each space. Verify samples against the producer or consumer.

## Check the result

Review one function at a time. From the comments and declaration alone, state what a caller supplies and what the operation returns, writes, or otherwise changes. For a complex process, also describe the key handoffs, state changes, or cause of the result. Read the explanation in order. Move definitions before the sentences that use them and connect transitions that skip a handoff or a cause. Open the body to check that account against the code and callers. If a simple contract names individual cleanup or selection rules, try reading just the combined outcome. Keep it as the whole account of those rules if it still explains how the output relates to the input. Verify referenced file and symbol names. Run Javadoc with doclint’s missing checks enabled, or use the project’s existing documentation checks for other formats. Inspect warnings for the declarations you documented, even when the command succeeds. For comment-only edits, check executable equivalence. Run relevant tests for code changes.

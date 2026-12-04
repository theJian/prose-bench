---
name: as-prose
description: Make runtime code easier for people to understand and review one function at a time. Use when improving readability or documenting modules and public APIs.
---

Write for a person scanning the source or a diff. Give them a picture of the module and enough context to review functions individually. Read the implementation, declarations, relevant callers, and tests. Preserve behavior and public interfaces unless changes are authorized.

## What each comment does

- **Module overview.** Use the language's module documentation convention. Explain what the module is, what problem it solves, and how its public entry points fit together. Make the main handoffs and ownership visible where they matter. A simple module can do this in one sentence.
- **Public API.** Use a doc comment or docstring by the declaration. Lead with what the operation accomplishes. Clarify what callers supply, receive, or change when the signature leaves it unclear. Explain the governing principle when it helps the reader understand the operation.
- **Inline comments.** Put a reason, invariant, or constraint beside the decision it explains. Let the code express routine mechanics.

## Match depth to the reader's question

For simple information, say enough for the reader to grasp the result at a glance. Use a single phrase for the overall effect of routine transformations. For example, this is the complete public comment for a routine import:

> Write the normalized, supported records from `source` to `destination`.
> Replaces the destination and reports the number imported.

For a function whose job is producing a new representation, summarize preprocessing as the overall change in fidelity, such as operating on a normalized subset. Save exact preprocessing rules for APIs whose purpose is to specify those rules. Describe shared formats precisely where producers and consumers must agree.

For an unfamiliar algorithm, a multi-stage handoff, or a stateful interaction, give the reader a mental model they can follow. Start with the big picture, then unpack the relationships that make it work. For example, an upload queue may need to explain how saving queues work, how a worker batches it, and why a retry can send a batch again. A flow diagram can show who hands data to whom, and a worked example can show what happens when a batch is retried. Give each idea enough room to make sense. In a long comment, separate the contract, the principle, and any example into distinct paragraphs.

## Format for human readers

Put the main idea first. Use paragraphs for distinct ideas, lists for parallel items, and backticks for identifiers in prose, including parameters, variables, functions, and types. Keep diagrams and examples easy to read in the source. Introduce a shared format in its module overview and show literal samples on their own indented or fenced lines when layout matters. For a row where a space is both a symbol and a separator, mark the row boundaries and explain each space. Verify samples against the producer or consumer.

## Check the result

Read the comments with the declarations before looking at function bodies. Check that a reader can grasp the result at a glance and explain the important relationships in a complex process. If a simple contract still lists a routine sequence, revise it to state its combined consequence. Check the explanation against the implementation and callers. For comment-only edits, check executable equivalence. Run relevant tests for code changes.

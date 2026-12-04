---
name: as-prose
description: Use when documenting modules and public APIs to explain their purpose, behavior, and key mechanisms.
---

Write for someone reading the source or a diff. Ground the explanation in the implementation, callers, and tests. Preserve behavior and public interfaces unless changes are authorized.

## What can the reader learn from the declaration?

Use the project's documentation conventions. A module overview explains its purpose and where callers enter. Public API documentation explains what callers supply, what they get back, and what changes. Check the documentation against the signature, including parameters the implementation ignores.

Summarize routine transformations by what the result preserves or changes. For example, “Write the normalized, supported records from `source` to `destination`. Replaces the destination and reports the number imported.” If callers depend on an exact format, describe the guarantee. When whitespace or boundaries carry meaning, show a literal example and verify it against the code that writes or reads it.

## Where does the reader need to understand why?

Explain the relationship that makes the result follow. For a Huffman tree, explain how a path determines a code before explaining how merging subtrees affects code length. For cooperating components, the reader may need to follow what one stage passes to the next and who owns the state. A worked example can make a retry or handoff concrete. Put local reasons and invariants beside the decisions they explain.

Read the result as a caller would, starting with the comments and declarations. Check that you can explain the contract and trace any mechanism it relies on, then check that account against the implementation. Verify that comment-only edits preserve executable code and run relevant tests for code changes.

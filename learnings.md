# Accepted lessons

For each lesson, describe what confused the reader and which guidance helped.
Give a concrete example showing what future output should preserve. Link to
the human feedback or accepted revision that supports the lesson.

Append new lessons. If a lesson changes, append a correction naming the
earlier lesson and explaining what changed.

## Show representative rows when the format matters

The Huffman codebook description made readers infer how a space could serve
as both a symbol and a separator. A short literal sample made the distinction
visible. In the accepted example, `"A 0"` is a letter row and `"  1"` is a
space-symbol row. The quotes mark row boundaries, and the two leading spaces
are the symbol and its separator. Check sample rows against the program that
writes or reads them.

[Review feedback](https://github.com/theJian/prose-bench/pull/1#discussion_r4624726032) ·
[Accepted revision](https://github.com/theJian/prose-bench/pull/2)

## Explain routine outcomes and connect the steps of complex processes

A line-by-line account of cleanup made the Huffman encoder's purpose harder
to find. Its public comment can summarize the normalized, supported input
and separately say what file is overwritten and what it reports. For the
tree algorithm, first explain how a path gives a code. That relationship
then explains why the one-symbol tree has an empty code and how merging
subtrees affects code length. Use a worked example when a handoff benefits
from concrete inputs and outputs.

## Check public documentation against the signature

A method overview that described the TCP echo protocol still left callers
guessing whether `main` used its command-line arguments. Document unused
parameters as well as the ones that affect the result. The accepted Java
example uses `@param args` for the ignored arguments. The Python password
generator explains the unused `fixed_length` in its docstring prose.

[Accepted revision](https://github.com/theJian/prose-bench/pull/6/files) ·
[Human acceptance](https://github.com/theJian/prose-bench/pull/6#issuecomment-7416393597)

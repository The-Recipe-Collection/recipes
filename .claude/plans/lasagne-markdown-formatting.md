# Plan: format lasagne.hu.md as valid Markdown

1. Put the dependency graph in a fenced `dot` block; fix the `lasagbe` node name typo.
2. Surround every heading and list with blank lines.
3. Nest the sub-steps (7.1, 4.1-4.7) under their parent step as bullets, keeping the
   literal numbers, because the `goto` steps refer to them.
4. Mark the control flow steps as inline code.
5. Remove the surplus trailing blank lines.

6. Replace the dependency graph with a PERT chart (activity on node: start, duration,
   finish). Split the ragu into 3h + 0.5h, so that the besamel runs parallel with its end.
7. Convert the PERT chart from `dot` to a Mermaid flowchart, which GitHub renders.
8. Fix the missing Hungarian accents and the misspelled words, outside the Mermaid block.

Out of scope: wording, quantities, step order.

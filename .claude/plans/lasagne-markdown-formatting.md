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
9. Rework the PERT chart: merge the split ragu (step 6) into one 3.5h activity and draw the
   besamel as a parallel branch. The besamel starts 3h after the ragu starts, i.e. in the
   last 0.5h of the ragu; both finish at 6.5h. Total time is unchanged.
10. The ragu takes 3.5-4h, depending on the tasting. Propagate the range through the chart
    (besamel start 6-6.5h, total 8-8.75h) and update the ragu heading.

Out of scope: wording, quantities, step order.

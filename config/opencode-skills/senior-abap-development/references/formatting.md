# ABAP formatting

Moved from `SKILL.md` §5. Read before formatting any ABAP file you write or patch.

Normalize every ABAP file you write or patch to the house layout, the same rules the
SE38 Pretty Printer applies (SAP help, "Features of the Pretty Printer"): 2 spaces per
nesting level and no tabs, one statement per line, uppercase keywords and built-ins, a
blank line between processing blocks, no trailing whitespace, and short end-of-line
comments aligned. Keep the diff minimal: never mix a re-indent of untouched lines into
a functional change. If the existing source was already unformatted, say so and format
it as a separate named step. A formatting-only diff is not evidence.

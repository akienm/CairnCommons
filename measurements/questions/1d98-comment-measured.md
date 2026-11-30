# Measurement for the 1d98 quiet-exemption comment (2026-11-24, akiendell, Windows; red reported by akienasus_cc_0)

Read cairn/tools/artifact/__main__.py at c7822c851, lines 123-126, and ran
`unhelped_sites(Path("."), "cairn/tools/artifact")` on that tree:

    ['cairn/tools/artifact/__main__.py: hand-builds CREATE_NO_WINDOW']

The only occurrence of the word CREATE_NO_WINDOW in the file is line 125, inside a comment. The call
it sits beside, `subprocess.run(cmd)`, builds no flag by hand: it passes none, on purpose. So the
scan's reading ("hand-builds") is false for this site, but the scan is a text scan by design
(windowless_spawn.py HAND_NEEDLES) and a comment is text.

What the comment must carry is the measurement: that a no-console-window child's stdout and stderr
vanished under a piped parent (measured 2026-11-23 on akiendell, ticket 1d9839da8c58). That claim
does not depend on the constant's spelling: "a child started with no console window" says the same
thing and names the date and the ticket. The constant's name adds nothing a reader acts on.

The scan is left as it is: teaching it to skip comments would change a tooth on windowless_spawn for
every component, which is a separate ticket and question, not this build's.

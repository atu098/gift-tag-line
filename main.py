"""The strangest gift tag: one line, written to entry.txt."""

# Draft notes (gift-tag-line, written for this entry only):
# 1. The brief wants a tag that changes the whole story of an ordinary
#    gift, so I started from the dullest Christmas present there is,
#    a sweater, and asked who would give it for a selfish reason.
# 2. Rejected: a tag from the cat to the tree, offering one ornament
#    in exchange for no 3 a.m. climbing. Cute, but cats wrecking
#    trees is a picture every reader has already seen a hundred times.
# 3. Rejected: a tag from HR doubling as a performance review. The
#    office angle is funny, yet it drags Christmas into work and the
#    gift itself never gets a chance to be part of the joke.
# 4. Rejected: grandma's lost dentures hiding in the fruitcake. It
#    has a twist, but the laugh leans on gross-out, not on a story.
# 5. The thermostat won because every household knows that war: one
#    person guards the dial, everyone else freezes in silence, and
#    nobody admits the sweater was ever about warmth or fashion.
# 6. Making the thermostat the giver flips the familiar gift: the
#    sweater stops being a present and becomes a negotiating tactic
#    from the one object in the house with real power over Dad.
# 7. "To: Dad" does heavy lifting in seven characters. Dads are the
#    classic thermostat tyrants, so no setup sentence is needed and
#    the reader casts the whole family from those two words alone.
# 8. The tag format itself is the frame: To, From, then the message.
#    Keeping that skeleton makes it read as a real tag found under
#    the tree rather than a one-liner wearing a tag costume.
# 9. The closing bargain is the engine: warmth is not given, it is
#    traded, and only after Dad accepts the sweater as a uniform.
# 10. A specific number beats a vague promise. Naming an exact
#     temperature makes the negotiation feel real and petty, which
#     is exactly the register a household thermostat would use.
# 11. No Santa, no reindeer, no puns on "sleigh" or "claus": the
#     brief rewards originality, and the strangest giver in the
#     house was hanging on the wall the whole time.
# 12. Length stays well under the 120-character gate on purpose;
#     a tag is a scrap of card, and the joke lands faster when the
#     reader is not wading through decoration to reach the deal.
# 13. Test I used: remove any clause and the story collapses. No
#     sweater, no tactic; no temperature, no bargain; no Dad, no war.
# 14. The program stays deliberately boring: validate the gate,
#     write the file, print the count. All the risk sits in the line.
# 15. Assertions fail loudly before any file is written, so a bad
#     edit can never slip a blank or overlong entry past the gate.
# 16. Output honours MAKEFUN_OUTPUT_DIR for local runs and defaults
#     to /output, matching how the grader invokes the entrypoint.
# 17. If the wording is ever touched again, re-run and watch the
#     printed count; the temperature clause is the one that can
#     silently push the tag past 120 characters.
# 18. Final check while drafting: it should make a reader picture
#     Dad, sweater on, glaring at the dial he no longer controls.

import os

LINE = (
    "To: Dad. From: The thermostat. It's a sweater. "
    "Wear it, and I'll consider 68 degrees."
)

MAX_CHARS = 120


def validate(line: str) -> None:
    """Hold the line to the gate: one line, 1 to 120 characters."""
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, gate is {MAX_CHARS}"


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()

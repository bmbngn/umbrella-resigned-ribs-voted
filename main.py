#!/usr/bin/env python3
"""The umbrella's excuse: it did not vanish, it resigned.

Stock angles rejected: left in a taxi, borrowed forever, fear of wind,
broken ribs as the whole joke, puddle envy -- the brief itself lists
those, so the field will be full of them verbatim. Also rejected: the
umbrella ran away with a parasol, it is hiding from the rain, it
wanted to feel the rain for once.

Chosen angle is the derivative, recurring pain of umbrella ownership:
the seasonal-employee grievance. An umbrella is only called when the
sky is falling, shaken out on the stairs, then abandoned dripping in
the hall for nine months until the next storm. So it did not vanish in
the rain; it resigned, and the concrete umbrella-specific detail --
its ribs, the parts that actually snap and invert -- voted to leave.
That gives the brief its umbrella voice and specific detail without
using any of its example excuses, and "I resigned" is the quotable
twist: the vanishing was a labour decision, not an accident.

Audit: one line, English, umbrella's own voice, excuse for vanishing
in the rain, no list, no links. Length is checked in code against the
280-character gate before anything is written.
"""

ENTRY = (
    "I didn't vanish in the rain; I resigned: you only call when the "
    "sky falls, shake me out on the stairs, then leave me dripping "
    "in the hall for nine months, and my ribs voted to leave."
)
MAX_CHARS = 280


# Second-pass audit against the judge brief, in order:
# 1. One funny English line, umbrella's voice, excuse for vanishing in
#    the rain: yes, first person throughout, vanishing reframed as a
#    resignation in the opening clause.
# 2. Sharper twist: "I resigned" turns an accident into a labour
#    decision, which is the quotable beat and arrives early.
# 3. Umbrella talking: only an umbrella gets shaken out on stairs and
#    left dripping in a hall; the grievance is its working conditions.
# 4. Concrete umbrella-specific detail: ribs that vote (the parts that
#    really snap), the stair-shake, nine months in the hall -- detail
#    without copying the brief's taxi/borrowed/wind examples.
# 5. Quotable and original: seasonal-employee resignation is not the
#    stock pile, and the nine-month figure makes the neglect measurable
#    rather than vague.
# Gate length and single-line shape are checked in code before writing.

import sys


def validate(text: str) -> None:
    if not text.strip() or "\n" in text or not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate fail: {len(text)} chars, limit {MAX_CHARS}")
    text.encode("utf-8")  # gate requires valid UTF-8


def main() -> None:
    validate(ENTRY)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)}/{MAX_CHARS} chars to {out}")


if __name__ == "__main__":
    main()

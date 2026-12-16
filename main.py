#!/usr/bin/env python3
"""Write the cold-email formula entry text to the output directory."""

import os
from pathlib import Path

ENTRY = """SUBJECT - pick one:
1. [FirstName], [metric] at [Company]?
2. [Peer] cut [pain] [X]% - the 3 steps
3. Idea for [Company]'s [team/page]
4. Quick teardown: your [page/process]

Hi [FirstName],

Saw [Company] just [signal: hired 3 AEs / launched X / opened Y]. At that stage, [role] teams usually lose [hours/$] to [specific pain] before [milestone].

We help [role]s at [company type] [outcome] in [timeframe]. [Customer], similar size, went from [before number] to [after number] in [N weeks] - without [hated cost/step].

Reply "send" and I'll send the exact 3-step breakdown (2-min read). No deck, no call unless you want one.

- [Name], [Title]

DAY-3 BUMP (same thread):
[FirstName], floating this up - want the [Customer] breakdown, or is [pain] already handled? Reply "send" or "handled".

BREAKUP (day 10):
Closing the loop, [FirstName]. If [pain] bites again in [quarter], reply "send" and I'll resend it. Either way, good luck with [signal/milestone].
"""


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, limit is 1000"
    # Self-checks: placeholders must be balanced so no broken [bracket]
    # reaches a sender, and all four subject variants must be present.
    assert text.count("[") == text.count("]"), "unbalanced placeholder brackets"
    subjects = [ln for ln in text.splitlines() if ln[:2] in {"1.", "2.", "3.", "4."}]
    assert len(subjects) == 4, f"expected 4 subject variants, found {len(subjects)}"
    assert text.count('Reply "send"') >= 2, "CTA must repeat in the follow-ups"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()

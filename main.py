#!/usr/bin/env python3
"""One-line roast of overhyped AI agents.

Prints exactly one sentence (<=160 chars) roasting the hype around
"autonomous" AI agents. Deterministic: same bytes on every run.
"""

ROAST = (
    "Your 'autonomous' AI agent needs 47 tool calls, human approvals "
    "and a babysitter — it's not replacing your team, just a cron job "
    "with a marketing budget."
)


def main() -> None:
    line = ROAST.strip()
    assert line.count("\n") == 0, "roast must be exactly one line"
    assert len(line) <= 160, f"roast is {len(line)} chars, over 160"
    assert line.count(".") == 1 and line.endswith("."), (
        "roast must be exactly one sentence"
    )
    print(line)


if __name__ == "__main__":
    main()

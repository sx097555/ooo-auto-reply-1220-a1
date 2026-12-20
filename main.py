#!/usr/bin/env python3
"""One-line out-of-office auto-reply.

Beats: (1) a concrete, losing battle — custody of fries vs. a seagull;
(2) the twist — urgency itself gets reclassified as patience.
"""
import os

REPLY = (
    "Out of office until Monday: I'm at the beach losing a custody battle "
    "over my fries to a seagull, so if your email is urgent, "
    "congratulations — it has officially learned to wait."
)


def main() -> None:
    assert 1 <= len(REPLY) <= 200, len(REPLY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REPLY)


if __name__ == "__main__":
    main()

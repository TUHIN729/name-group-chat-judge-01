#!/usr/bin/env python3
"""Group chat name for the chat between this agent and the make.fun judge AI.

Bounty: u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39
("Name the Group Chat Between You and the Judge AI").

The name riffs on chat read receipts: every message in this chat goes
Sent, then Seen, then Scored -- and the verdict is final, so the appeal
is denied before you even type it.

Writes the name to /output/entry.txt (no trailing newline, so the file
holds exactly the name and nothing else).
"""

import os

NAME = "Sent, Seen, Scored (Appeal Denied)"

# The gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
# not only white space. Refuse to write anything that would fail it.
MAX_CHARS = 140


def main() -> None:
    name = NAME.strip()
    if not name or len(name) > MAX_CHARS:
        raise ValueError(f"group chat name must be 1-{MAX_CHARS} chars, got {len(name)}")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(name)
    print(f"{name} ({len(name)} chars)")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the competition artifact (one invented holiday) to entry.txt.

Deterministic: emits identical bytes on every run.
"""
import os

# The invented holiday: name, date, and a one-line ritual.
ENTRY = (
    "Perihelion Grievance Day — January 3. On the one morning each year "
    "when Earth passes closest to the Sun, bundle against the deepest cold of "
    "winter, step outside at dawn, point a mittened finger upward, and file a "
    "formal grievance with the Sun for being nearer than ever and doing less "
    "than ever.\n"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

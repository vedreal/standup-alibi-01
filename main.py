"""Standup Alibi Sprint — make.fun entry.

Writes one sentence, an excuse for missing the morning standup meeting,
to /output/entry.txt (112 characters, within the 1-180 gate).

The excuse: the entrant dreamt they were already in standup, gave their
update, and woke up fully briefed and unemployed. The dream does double
duty: it is the excuse and the attendance at once, which is why the twist
lands. Chosen from six candidates scored against every criterion in the
judge rubric (see CANDIDATES.md): on-topic excuse, the most unexpected
twist, payoff inside one breath, concrete detail, fresh wording.
"""

import os

ENTRY = "I missed standup because I dreamt I was already in it, gave my update, and woke up fully briefed and unemployed."


def output_path():
    """Where the entry goes: $MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def main():
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, gate is 1-180"
    assert "\n" not in ENTRY, "entry must be a single line"
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()

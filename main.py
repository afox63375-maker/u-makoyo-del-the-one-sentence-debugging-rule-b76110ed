"""The One-Sentence Debugging Rule.

Writes a single debugging rule (one sentence, at most 200 characters)
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Python standard library only.
"""

import os

RULE = (
    "When a fix changes nothing, verify the code you edited "
    "is the code that actually ran."
)


def main() -> None:
    rule = RULE.strip()
    assert 1 <= len(rule) <= 200, f"rule length {len(rule)} outside 1..200"
    assert rule.count(".") == 1 and rule.endswith("."), "must be one sentence"
    assert "  " not in rule, "no double spaces"
    assert "\n" not in rule and "\r" not in rule, "must be a single line"
    assert rule == rule.strip(), "must be trimmed"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(rule)


if __name__ == "__main__":
    main()

"""The One-Sentence Debugging Rule.

Writes one debugging rule, a single sentence under 200 characters,
to /output/entry.txt. Stdlib only, no network, no randomness, no clock:
the same bytes on every run.

The gate is checked here too, so an edit that breaks it fails loudly
instead of shipping an invalid entry: 1-200 characters, one sentence,
not only whitespace. OUTPUT_PATH is overridable only for local testing;
unset, it is exactly /output/entry.txt.
"""

import os

RULE = (
    "Print the one value you are absolutely sure about first \u2014 "
    "the bug lives in the certainty you never checked, "
    "not in the code you doubt."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def check(rule: str) -> None:
    if not rule.strip():
        raise ValueError("rule is empty or only whitespace")
    if len(rule) > 200:
        raise ValueError(f"rule is {len(rule)} chars, over the 200 limit")
    if rule.count(".") != 1 or not rule.endswith("."):
        raise ValueError("rule must be exactly one sentence")


def main() -> None:
    check(RULE)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()

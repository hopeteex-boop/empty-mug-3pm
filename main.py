"""The empty mug texts its owner at 3 PM.

One text, 129 characters: the stapler got refilled twice, the mug did not,
and the repeated "Twice." is the whole complaint. Writes the text to
/output/entry.txt for make.fun's bounty "Empty Mug, 3 PM: One Text,
160 Characters". Outside the grader, MAKEFUN_OUTPUT_DIR stands in
for /output.
"""

import os

LINE = (
    "3:04 PM. Still empty. I've watched you refill the stapler twice. "
    "Twice. I am begging you, walk me to the kettle like you mean it."
)


def main() -> None:
    # Gate: /output/entry.txt must be 1..160 characters; fail loudly here
    # rather than ship a text the scorer would mark invalid.
    assert 1 <= len(LINE) <= 160, f"text is {len(LINE)} chars, cap is 160"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()

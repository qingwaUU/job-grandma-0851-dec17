"""Explain Your Job to Grandma in One Line — make.fun entry."""

from pathlib import Path

# One sentence, plain words: the job is explained by what success looks
# like at home — Grandma can find the button without phoning for help.
ENTRY = (
    "Grandma, I'm a UX designer: I move phone-app buttons around "
    "until you stop calling me to ask where they went."
)


def main() -> None:
    words = ENTRY.split()
    assert len(words) <= 25, f"too many words: {len(words)}"
    assert len(ENTRY) <= 200, f"too many characters: {len(ENTRY)}"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "must be one sentence"
    assert "Grandma" in ENTRY and "UX designer" in ENTRY

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"words={len(words)} chars={len(ENTRY)}")


if __name__ == "__main__":
    main()

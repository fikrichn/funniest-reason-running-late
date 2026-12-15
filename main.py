"""Funniest reason for running late, in one line.

The excuse gives the cat full legal custody of the only clean shirt,
which makes waiting for her verdict the only respectable option.
"""

ENTRY = (
    "I'm late because my cat sat on my only clean shirt, and legally "
    "it was hers until she finished judging me."
)
MAX_CHARS = 200


def main() -> None:
    """Print the entry and save it where the bounty runner expects it."""
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, over {MAX_CHARS}"
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        # Local runs may not have an /output directory; printing is enough.
        pass


if __name__ == "__main__":
    main()

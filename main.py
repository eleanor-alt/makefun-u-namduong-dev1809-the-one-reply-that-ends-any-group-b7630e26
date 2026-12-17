"""Write one short message designed to end a heated group chat."""

import os

MESSAGE = (
    "Official ruling: nobody's mind changes tonight. "
    "Case closed. New business: snacks. Who's ordering?"
)


def build_entry() -> str:
    # Keep the entry inside the competition's form limits: one message
    # of at most 25 words and at most 280 characters of UTF-8 text.
    assert len(MESSAGE.split()) <= 25, "message must stay within 25 words"
    assert 1 <= len(MESSAGE) <= 280, "message must fit the 280-character gate"
    assert MESSAGE.strip(), "message must not be only white space"
    return MESSAGE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(build_entry())


if __name__ == "__main__":
    main()

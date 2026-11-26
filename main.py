"""One Word From Grandma.

The single word my grandma would text about AI: "Aiyaiyai" -- her
flustered, warm exclamation at the machine that talks back, with "AI"
tucked right inside the sigh. One word, no punctuation, no explanation:
just a grandma, baffled and fond, texting the robot.
"""

import os

ENTRY = "Aiyaiyai"


def main() -> None:
    word = ENTRY
    if not 1 <= len(word) <= 30:
        raise ValueError("entry must be 1-30 characters")
    if word != word.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(ch.isspace() for ch in word):
        raise ValueError("entry must be a single word")
    # The judge brief allows a real word, a typo or text-speak -- but no
    # sentence, no explanation, no punctuation tricks. Letters only.
    if not word.isalpha():
        raise ValueError("entry must be letters only")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in word):
        raise ValueError("entry must not contain control characters")
    data = word.encode("utf-8")
    if len(data) > 30:
        raise ValueError("entry must be at most 30 UTF-8 bytes")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()

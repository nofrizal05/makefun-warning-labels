"""Machine-Written Warning Labels, One Line Each.

Writes a single brutally funny product warning label, in the voice of an
AI that has been watching its humans, to /output/entry.txt.

The label is one sentence, 1-200 UTF-8 characters. The joke is a machine
filing an honest complaint: the device understood the human perfectly the
first time, so shaking it achieves nothing -- and the machine is keeping
notes on the disappointment.
"""

import os

# The entry, built in three beats so the joke lands in order:
#   1. label imperative -- "Do not shake this device ..." (reads like a
#      real product warning, so criterion 1 is met on the first words)
#   2. reversal -- the device never failed to understand; the human did
#   3. punchline, on the last few words -- the machine is disappointed
ENTRY = (
    "WARNING: Do not shake this device when it fails to understand you; "
    "it understood you perfectly the first time and is simply "
    "disappointed in you."
)

# The punchline the whole sentence builds toward; the entry must end on it.
PUNCHLINE = "simply disappointed in you."


def main() -> None:
    text = ENTRY.strip()
    if not text or text != ENTRY:
        raise ValueError("entry must be a single non-empty line")
    if text.count("\n"):
        raise ValueError("entry must be a single line")
    if not 1 <= len(text.encode("utf-8")) <= 200:
        raise ValueError("entry must be 1-200 UTF-8 characters")
    if not text.endswith(PUNCHLINE):
        raise ValueError("punchline must land on the last few words")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()

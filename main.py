"""Write the Wallet's One-Line Yelp Review entry to /output/entry.txt."""
import os

# The review is built from short pieces so the file stays easy to read.
PARTS = [
    "\u2605\u2606\u2606\u2606\u2606 My owner bought a kayak at 2 a.m.,",
    "pays for a gym he last visited in spring,",
    "and still asks why I am empty.",
    "I am not a budget, I am a witness.",
]

ENTRY_TEXT = " ".join(PARTS)


def write_entry():
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    target = os.path.join(destination, "entry.txt")
    assert 1 <= len(ENTRY_TEXT) <= 199, "entry must be 1 to 199 characters"
    with open(target, "w", encoding="utf-8") as stream:
        stream.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()

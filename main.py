"""Funniest Error Message entry: one sentence, written to /output/entry.txt."""
from pathlib import Path

# 24 words, one sentence; the bounty caps the sentence at 25 words.
ENTRY = "Error 409: Conflict — the umbrella you packed for rain and the sunshine outside cannot both be right, yet here you are, holding both."
MAX_WORDS = 25

def main():
    line = ENTRY.strip()
    if "\n" in line or len(line.split()) > MAX_WORDS:
        raise ValueError("entry must be one sentence of at most 25 words")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()

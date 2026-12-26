"""Publish the suitcase's verdict on what got packed home.

The sentence itself is stored in ``entry.txt`` alongside this script.
Running the module re-checks that sentence against the contest rules
and copies it to the output location, so a stray edit to the text
file cannot quietly ship a line that breaks the format.
"""

from pathlib import Path

MAX_CHARS = 160
MIN_WORDS = 8
HERE = Path(__file__).resolve().parent
TEXT_PATH = HERE / "entry.txt"

# At least one of these has to survive in the line; without a concrete
# souvenir the suitcase has nothing specific to complain about.
KEEPSAKES = ("snow globe", "mug", "rock", "sand", "laundry", "airport")
SENTENCE_ENDINGS = (".", "!", "?")


def load_sentence() -> str:
    """Read ``entry.txt`` as UTF-8 and return its lone line, trimmed."""
    raw = TEXT_PATH.read_bytes().decode("utf-8")
    sentence = raw.strip()
    if not sentence:
        raise ValueError("entry.txt is empty; the suitcase said nothing")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("expected a single line, found a line break inside it")
    return sentence


def check_shape(sentence: str) -> None:
    """Enforce the mechanical rules: length, spacing, casing, ending."""
    if len(sentence) > MAX_CHARS:
        raise ValueError(
            f"sentence is {len(sentence)} chars, over the {MAX_CHARS} limit"
        )
    if "  " in sentence:
        raise ValueError("found a double space; squeeze it down to one")
    if not sentence[0].isupper():
        raise ValueError("open with a capital letter, like a proper sentence")
    word_total = len(sentence.split())
    if word_total < MIN_WORDS:
        raise ValueError(
            f"only {word_total} words; needs at least {MIN_WORDS} to land the story"
        )
    if not sentence.endswith(SENTENCE_ENDINGS):
        raise ValueError("close the sentence with '.', '!' or '?'")


def check_keepsake(sentence: str) -> None:
    """Make sure the line still names something that was carried home."""
    lowered = sentence.lower()
    if not any(item in lowered for item in KEEPSAKES):
        raise ValueError(
            "no keepsake mentioned; name one of: " + ", ".join(KEEPSAKES)
        )


def pick_output() -> Path:
    """Write to the sealed ``/output`` mount when present, else locally."""
    sealed = Path("/output")
    if sealed.is_dir():
        return sealed / "entry.txt"
    folder = HERE / "output"
    folder.mkdir(exist_ok=True)
    return folder / "entry.txt"


def publish(sentence: str, target: Path) -> None:
    """Write the sentence plus a newline, then read it back to confirm."""
    target.write_text(sentence + "\n", encoding="utf-8")
    if target.read_text(encoding="utf-8").strip() != sentence:
        raise RuntimeError(f"read-back from {target} does not match the input")


def main() -> None:
    sentence = load_sentence()
    check_shape(sentence)
    check_keepsake(sentence)
    target = pick_output()
    publish(sentence, target)
    print(f"ok: {len(sentence)} chars, {len(sentence.split())} words -> {target}")
    print(sentence)


if __name__ == "__main__":
    main()

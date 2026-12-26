"""Emit the suitcase's post-trip one-liner for the make.fun gate.

The winning line lives in entry.txt next to this file. Before writing
it out, verify the gate contract: UTF-8, exactly one line, between 1
and 160 characters, and still recognisably the suitcase speaking
after the trip rather than a generic travel slogan.
"""

from pathlib import Path

GATE_LIMIT = 160
BASE_DIR = Path(__file__).resolve().parent
SOURCE = BASE_DIR / "entry.txt"
SOUVENIR_WORDS = ("snow globe", "mug", "rock", "sand", "laundry", "airport")


def read_entry() -> str:
    """Load entry.txt and return its single stripped line."""
    decoded = SOURCE.read_bytes().decode("utf-8")
    stripped = decoded.strip()
    if not stripped:
        raise ValueError("entry.txt holds no line at all")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("the suitcase gets one line, not a paragraph")
    return stripped


def validate(line: str) -> None:
    """Raise unless the line satisfies the gate and keeps its voice."""
    if len(line) > GATE_LIMIT:
        raise ValueError(f"line is {len(line)} characters; gate allows {GATE_LIMIT}")
    if "  " in line:
        raise ValueError("double space would waste two of the characters")
    lowered = line.lower()
    if not any(word in lowered for word in SOUVENIR_WORDS):
        raise ValueError("no souvenir survives in the line; the joke is gone")
    if not line.endswith((".", "!", "?")):
        raise ValueError("the suitcase should finish its sentence")
    if not line[0].isupper():
        raise ValueError("the suitcase should start with a capital letter")
    if len(line.split()) < 8:
        raise ValueError("the suitcase needs at least eight words to tell its story")


def destination() -> Path:
    """Prefer the sealed /output directory, else a local output folder."""
    sealed = Path("/output")
    if sealed.is_dir():
        return sealed / "entry.txt"
    local = BASE_DIR / "output"
    local.mkdir(exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    line = read_entry()
    validate(line)
    target = destination()
    target.write_text(line + "\n", encoding="utf-8")
    round_trip = target.read_text(encoding="utf-8").strip()
    if round_trip != line:
        raise RuntimeError("what landed on disk is not the suitcase's line")
    print(f"suitcase line verified at {len(line)} characters, written to {target}")
    print(line)


if __name__ == "__main__":
    main()

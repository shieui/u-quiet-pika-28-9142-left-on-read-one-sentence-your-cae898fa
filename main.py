"""Write the one-sentence left-on-read excuse to /output/entry.txt."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, I read your message in the shower, delivered a brilliant reply "
    "to the shampoo bottle, and by the time I dried off my brain had filed "
    "the whole conversation under handled."
)
LIMIT = 240


def check_sentence(text: str) -> str:
    cleaned = " ".join(text.split())
    if not cleaned or len(cleaned) > LIMIT:
        raise ValueError("excuse must be 1-240 characters")
    if cleaned.count(".") != 1 or not cleaned.endswith("."):
        raise ValueError("excuse must be exactly one sentence")
    # The brief bans links, handles and file references, so screen for the
    # characters that would smuggle one in before the line is ever written.
    if any(token in cleaned for token in ("http", "www.", "@", "/", "\\")):
        raise ValueError("excuse must stand alone with no links or handles")
    return cleaned


def main() -> None:
    sentence = check_sentence(EXCUSE)
    folder = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    staging = folder / ".entry.txt.part"
    staging.write_text(sentence + "\n", encoding="utf-8")
    os.chmod(staging, 0o644)
    os.replace(staging, target)
    if target.read_text(encoding="utf-8") != sentence + "\n":
        raise ValueError("written excuse differs from the checked sentence")


if __name__ == "__main__":
    main()

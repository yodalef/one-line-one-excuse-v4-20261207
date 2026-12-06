# One Line, One Excuse - one funny sentence excusing another game delay.
# Revision: a concrete, believable excuse - the working save system nobody dares touch.
import os

TEXT = "We are delaying the game again because the save system works perfectly, and nobody on the team can remember how we did it, so we are afraid to touch it."
LIMIT = 200


def entry():
    text = TEXT.strip()
    assert text, "entry must not be empty"
    assert len(text) <= LIMIT, "entry exceeds the character limit"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()

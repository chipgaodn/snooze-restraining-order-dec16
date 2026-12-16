"""Write one line: the funniest excuse for hitting snooze one more time."""

import os

# The buffering draft was a generic tech metaphor; a pillow taking out a
# restraining order against responsibilities is more specific and absurd.
LINE = (
    "My pillow filed a restraining order against my responsibilities, "
    "so legally I had to stay in bed nine more minutes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

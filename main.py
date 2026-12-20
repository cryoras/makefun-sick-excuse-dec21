import os

# The gag borrows a plumber's dread quote, so the diagnosis lands without naming an illness.
# Stepped back gives a visual beat before the quoted punchline, then like a plumber seals it.
# At 113 characters the excuse stays one line and well inside the 160-character gate.
TEXT = "Can't come in: my doctor looked in my throat, stepped back, and said 'ooh, that's gonna cost you' like a plumber."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()

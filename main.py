import os

# Joke: the tag is a plea from inside the gift itself — the snow globe's
# tiny residents experience every festive shake as an earthquake.
LINE = "To: Whoever shakes this. From: The snow globe people. Christmas is earthquake season here. We have tiny families."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

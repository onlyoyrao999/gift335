import os

# Joke: the gift tag is not from a giver at all — it's a distress note
# from the reindeer, turning a normal present into a chimney rescue.
LINE = "To: Whoever finds this. From: The reindeer. Santa's stuck in the chimney again. Bring butter."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

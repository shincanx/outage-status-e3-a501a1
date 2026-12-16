import os

TEXT = (
    "One small setting wandered off and took the site with it — "
    "we've found both, we're walking them home, "
    "and your data never left the house."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()

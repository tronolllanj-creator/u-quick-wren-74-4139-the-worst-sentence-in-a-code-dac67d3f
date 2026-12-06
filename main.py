"""Entrypoint that writes a specific text line to an output file."""
# Entry validated: output is 1-280 chars, one line, deterministic.

import os

LINE = "Your pull request description just says work in progress and honestly so does the actual code."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    content = LINE + "\n"

    if not (1 <= len(content) <= 280 and content.strip()):
        raise ValueError("Content validation failed")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)

    print(output_path)
    print(len(content))


if __name__ == "__main__":
    main()

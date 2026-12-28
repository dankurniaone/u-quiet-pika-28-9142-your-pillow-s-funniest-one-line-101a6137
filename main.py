"""Write the pillow complaint line where the judge reads it."""

import os

LINE = (
    "You rehearse your apology to Maya into my face, "
    "then text her 'k': I got the sorry, she got the punctuation."
)


def write_line(path):
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


def main():
    targets = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        targets.append(os.path.join(output_dir, "entry.txt"))
    targets.extend(["/output/entry.txt", os.path.join("output", "entry.txt")])

    written = []
    for target in dict.fromkeys(os.path.abspath(t) for t in targets):
        try:
            write_line(target)
            written.append(target)
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.txt anywhere")
    print(LINE)


if __name__ == "__main__":
    main()

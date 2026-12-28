import os

LINE = "You rehearse your apology to Maya into my face, then text her 'k': I got the tears, she got a consonant."


def output_dirs():
    seen = []
    for candidate in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "./output"):
        if candidate and candidate not in seen:
            seen.append(candidate)
    return seen


def write_entry():
    for target in output_dirs():
        try:
            os.makedirs(target, exist_ok=True)
            with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()

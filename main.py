import os

LINE = (
    "He's hacking at his sister's birthday cake, mumbling "
    "\"it's losing moisture\"; Grandma takes the breakfast blame "
    "— she needs her teeth in for this crime."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

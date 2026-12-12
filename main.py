import os

ENTRY = "★☆☆☆☆ I went in the mug at 2:13 a.m., third packet this week, 9 a.m. exam unopened — you didn't buy dinner, you bought a witness."
assert 1 <= len(ENTRY) <= 199 and ENTRY.strip()


def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

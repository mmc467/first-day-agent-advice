import os

LINE = "Keep a tiny notebook of names, preferences, and promises; on day one, trust isn't brilliance — it's remembering what mattered yesterday."


def main():
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()

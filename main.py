import os

LINE = "In 2030, job interviews will be your AI answering their AI while you nod like a proud parent."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

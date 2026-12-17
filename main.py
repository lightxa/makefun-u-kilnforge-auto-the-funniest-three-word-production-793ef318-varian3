import os

ENTRY = "Latency Became Geology (p99 requests now return as fossils)"


def main():
    text = ENTRY.strip()
    assert len(text) <= 140
    assert len(text.split("(", 1)[0].split()) == 3
    assert text.endswith(")") and "(" in text
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        beside = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(beside, "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()

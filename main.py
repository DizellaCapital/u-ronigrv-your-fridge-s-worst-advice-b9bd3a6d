import os

ENTRY = "I checked \u2014 the yogurt\u2019s only been bulging since Tuesday, so squeeze it flat, eat it anyway, and if your stomach argues later, remind it who pays the electric bill."


def main():
    text = ENTRY.strip()
    if not text or "\n" in text or not 1 <= len(text) <= 280:
        raise ValueError("entry must be one line of 1-280 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

import os

SENTENCE = (
    "In our defense, we jangle in your coat pocket all day while the spare "
    "under the flowerpot takes all the glory, so tonight we locked ourselves "
    "in as newly promoted indoor keys."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()

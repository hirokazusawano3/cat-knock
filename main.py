import os

TEXT = """You left Dave's favourite mug exactly 4 centimetres from the counter's edge and walked away whistling, so I simply finished the journey you started - gravity did the paperwork, I just signed it with one paw."""


# Construction notes: the excuse is built as witnessed micro-event first
# (a mug left 4 centimetres from an edge, a human walking away whistling),
# then the reframe - the cat claims no malice, only paperwork: gravity
# filed it and one paw signed. The cat never apologises.


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()

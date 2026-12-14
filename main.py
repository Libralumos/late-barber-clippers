import os

EXCUSE = "Sorry I'm late — my barber's clippers died halfway, and I refused to arrive looking like a before-and-after photo."


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    write_entry()

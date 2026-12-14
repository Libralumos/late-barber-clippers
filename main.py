import os

SETUP = "Sorry I'm late — my barber's clippers died halfway,"
PUNCHLINE = "and I refused to arrive looking like a before-and-after photo."
EXCUSE = " ".join([SETUP, PUNCHLINE])


def write_entry():
    target = os.path.join("/output", "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    write_entry()

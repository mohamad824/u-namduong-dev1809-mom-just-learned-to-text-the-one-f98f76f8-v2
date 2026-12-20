"""Mum's very first text message, whispered for safety."""

import os

TEXT = (
    "HELLO DARLING IT'S MUM. I'M WHISPERING INTO THE PHONE SO THE "
    "TEXT ISN'T LOUD. THE BOY SAYS I CAN SEE YOU READING THIS."
)


def main():
    assert len(TEXT) <= 120, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()

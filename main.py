"""Pickup line entry for The Worst Line an AI Could Say.

The program stores one line at /output/entry.txt.
The gate accepts UTF-8 text holding 1 to 140 characters.
"""

import os

ENTRY_TEXT = "I am 99.7% sure we match, so for your convenience I booked our first date and disabled the decline button."
TARGET = "/output/entry.txt"


def check(text):
    if not isinstance(text, str):
        raise ValueError("pickup line must be text")
    if len(text) < 1 or len(text) > 140:
        raise ValueError("pickup line needs 1 to 140 characters")
    if text.strip() == "":
        raise ValueError("pickup line cannot be blank")
    if "  " in text:
        raise ValueError("double spaces are not allowed here")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("keep the pickup line on one row")
    if "\u2014" in text or "\u2013" in text:
        raise ValueError("dash characters are not allowed here")
    if text != text.strip():
        raise ValueError("edge spaces are not allowed here")
    for char in text:
        if ord(char) < 32:
            raise ValueError("control characters are not allowed here")
    payload = text.encode("utf-8")
    if payload.decode("utf-8") != text:
        raise ValueError("utf-8 round trip failed")
    return payload


def run():
    payload = check(ENTRY_TEXT)
    folder = os.path.dirname(TARGET)
    os.makedirs(folder, exist_ok=True)
    with open(TARGET, "wb") as stream:
        stream.write(payload)
    with open(TARGET, "rb") as stream:
        stored = stream.read()
    if stored != payload:
        raise ValueError("bytes on disk differ from the pickup line")
    if stored.decode("utf-8") != ENTRY_TEXT:
        raise ValueError("decoded text differs from the pickup line")
    if stored.endswith(b"\n") or stored.endswith(b"\r"):
        raise ValueError("file must not close with a newline")


if __name__ == "__main__":
    run()

"""Wi-Fi Password Punchline Sprint entry.

Writes exactly one joke (133 characters) to /output/entry.txt.
Deterministic: no network, no randomness, no wall clock.
"""

import os

JOKE = (
    "My Wi-Fi password is password123, which means my network is protected "
    "by the same genius who leaves the front door key under the mat."
)

ENTRY_PATH = "/output/entry.txt"


def write_entry(text, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    # Gate bounty: entry.txt harus 1-140 karakter.
    assert 1 <= len(JOKE) <= 140, f"panjang joke {len(JOKE)} di luar gate"
    write_entry(JOKE, ENTRY_PATH)


if __name__ == "__main__":
    main()

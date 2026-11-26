"""Tell a Whole Story in 32 Characters — make.fun entry.

Writes one Wi-Fi network name (29 characters) to /output/entry.txt.
The name lands a joke and implies a whole story in the few words a
passer-by sees in a phone's network list: somebody is secretly splitting
their Wi-Fi bill with the neighbours, and begs the reader not to tell.
"""

import os

NAME = "The Neighbors Pay Half. Shhh."

assert 1 <= len(NAME) <= 32, f"name is {len(NAME)} characters, must be 1-32"
assert NAME.strip(), "name must not be only whitespace"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NAME)


if __name__ == "__main__":
    main()

# SPDX-License-Identifier: MIT
"""Write the one-line excuse entry to /output/entry.txt."""

import os

# Final line, polished for a lived-in timestamp, one clear image, and the
# punch landing on the last three words.
EXCUSE = (
    "Sorry — my toddler locked me in the bathroom at 8:58 and only slid "
    "my phone under the door after I said please."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()

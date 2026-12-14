# SPDX-License-Identifier: MIT
"""Write the one message I wish I could unsend to entry.txt."""

import os

MESSAGE = (
    "mom don't come saturday. you'll cry, take photos of yourself crying, "
    "then tell everyone how hard my graduation was for you. stay home."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE)


if __name__ == "__main__":
    main()

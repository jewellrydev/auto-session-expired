#!/usr/bin/env python3
"""Write the one-line expired-session rewrite to /output/entry.txt."""

import os

ENTRY = (
    "Your session expired at the final step of checkout, so Dan's birthday "
    "gift for his wife is back in the cart, his 2FA code is already dead, "
    "and the only thing still logged in is his regret."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

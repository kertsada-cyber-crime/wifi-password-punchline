#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint.

Writes one original one-line joke about Wi-Fi passwords to
/output/entry.txt. The joke plays on the sticky note under the router:
the password is right there for anyone bold enough to flip the router
over, so the only people locked out are the polite ones.
"""

import os

JOKE = (
    "The Wi-Fi password is taped under the router, so the only people "
    "locked out are the ones too polite to flip it over."
)


def main() -> None:
    # The gate requires 1-140 UTF-8 characters, not only whitespace.
    assert 1 <= len(JOKE) <= 140, f"joke is {len(JOKE)} chars"
    assert JOKE.strip() == JOKE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()

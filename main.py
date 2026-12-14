"""Entry #258: one-line overslept excuse (120 chars)."""
import os

LINE = (
    "Missed the 6:03 from Cikini: my cat unplugged the power strip "
    "to sleep on the warm adapter, so my 5:30 alarm never rang."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # Gate wants 1-120 UTF-8 chars: write the line stripped, no trailing newline.
    text = LINE.strip()
    assert 1 <= len(text) <= 120, len(text)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()

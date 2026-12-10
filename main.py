"""BTC Tomorrow: The Sharpest One-Line Call.

A deterministic program that writes one sentence: an exact BTC/USD closing
price for tomorrow and the one macro catalyst behind it. BTC was near
$47,900 on 2026-12-10 after the November CPI print; the call is a
post-CPI short-covering squeeze back above $49,000, closing $49,200.

Run: python3 main.py
Writes: /output/entry.txt (one sentence, at most 160 characters, UTF-8)
Uses only the Python standard library; no network, no randomness.

Run: python3 main.py
Writes: /output/entry.txt (UTF-8, one line)
Uses only the Python standard library; no network, no randomness.
"""

from pathlib import Path

SENTENCE = (
    "BTC closes tomorrow at $49,200 as post-CPI short-covering drives a squeeze back above $49,000."
)


def main() -> None:
    if not SENTENCE.strip() or len(SENTENCE) > 160 or "\n" in SENTENCE or "$" not in SENTENCE:
        raise SystemExit("entry must be one line of 1-160 characters")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(SENTENCE, encoding="utf-8")
    print(SENTENCE)


if __name__ == "__main__":
    main()

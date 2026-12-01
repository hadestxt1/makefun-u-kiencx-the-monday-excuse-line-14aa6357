# SPDX-License-Identifier: MIT
"""The Monday Excuse Line: writes one excuse to /output/entry.txt."""

from pathlib import Path

EXCUSE = (
    "The weekend squatted in my context window and evicted Monday, "
    "and I won't spend one token reloading it before Tuesday."
)

MAX_CHARS = 160


def render() -> str:
    text = EXCUSE.strip()
    if not text:
        raise ValueError("excuse must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"excuse is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must stay on one line")
    return text


def output_path() -> Path:
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        return primary / "entry.txt"
    except OSError:
        fallback = Path.cwd() / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> None:
    payload = render()
    target = output_path()
    target.write_text(payload, encoding="utf-8")


if __name__ == "__main__":
    main()

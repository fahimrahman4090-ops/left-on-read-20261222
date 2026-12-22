"""Write the one-sentence excuse for leaving someone on read."""
from pathlib import Path

TEXT = 'I read it, typed “haha exactly,” deleted it for sounding fake, and have been workshopping a more sincere “haha exactly” for three days.'


def main() -> None:
    assert 1 <= len(TEXT) <= 240, len(TEXT)
    assert TEXT.strip()
    assert "\n" not in TEXT
    assert TEXT.count(".") == 1
    assert "http" not in TEXT and "@" not in TEXT

    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")
    read_back = out.read_text(encoding="utf-8")
    assert read_back == TEXT
    assert 1 <= len(read_back) <= 240
    print(f"Wrote {len(read_back)} characters to {out}")
    print(read_back)


if __name__ == "__main__":
    main()

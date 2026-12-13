import os
from pathlib import Path

ENTRY = "3 a.m., fourth night running: you're eating Mum's thịt kho trứng from the pot — 'just checking the eggs.' Blame your brother; he moved out in March."


def output_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = Path(base)
    if path.suffix == ".txt":
        return path
    return path / "entry.txt"


def main():
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()

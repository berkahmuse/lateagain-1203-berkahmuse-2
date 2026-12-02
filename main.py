from pathlib import Path

ENTRY = (
    "Sorry I'm late — we sat twelve minutes while a passenger fished his "
    "wedding ring out of the bus fare box with a bent paperclip."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

import os
import tempfile

ENTRY = (
    "I open the fridge at midnight pretending I came for water; "
    "the leftover pasta politely pretends it's my first visit tonight."
)


def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    fd, temp_path = tempfile.mkstemp(dir=output_dir, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
        os.replace(temp_path, entry_path)
    except BaseException:
        if os.path.exists(temp_path):
            os.unlink(temp_path)
        raise

    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()

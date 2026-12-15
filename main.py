"""Entry program: writes the one-line entry to /output/entry.txt."""

import os

ENTRY = "Sorry — I spent two days making it look 'basically done' for the status update, then one day actually doing it. It's properly done now; next time I'll skip the theatre."


def write_entry() -> str:
    """Write ENTRY to /output/entry.txt, falling back to a local output dir."""
    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY + "\n")
            return path
        except OSError:
            continue
    raise OSError("no writable output directory found")


if __name__ == "__main__":
    print(write_entry())
    print(ENTRY)

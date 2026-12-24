"""Still Zipped by the Door.

Entry program for the make.fun bounty "One Line From Your
Suitcase After the Trip": the suitcase, unopened by the door,
finally mentions the stairs. Deadpan, tired, and 122
characters against a 160-character gate.
"""

import pathlib

LINE = (
    "I've been by the door with your whole trip still zipped "
    "inside me, and you haven't asked once how I feel about "
    "the stairs."
)
CHAR_LIMIT = 160


def write_entry() -> pathlib.Path:
    """Write LINE to /output/entry.txt, else ./output/entry.txt."""
    assert 1 <= len(LINE) <= CHAR_LIMIT
    assert LINE.strip()
    for folder in (pathlib.Path("/output"), pathlib.Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(LINE, encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("no writable output folder")


if __name__ == "__main__":
    written = write_entry()
    print(LINE)
    print(f"{len(LINE)}/{CHAR_LIMIT} characters -> {written}")

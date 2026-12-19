"""Departure-board excuse for the late-to-work one-liner bounty.

The joke is a courtesy delay: my train did not break down, it paused
out of respect so a grander train could enjoy being noticed. This
script files that single sentence where the grader expects it.
"""

import os
from pathlib import Path

# The exact entry line, kept on one source line so it is easy to audit.
PLATFORM_NOTICE = "I left on time, but my train stopped to let a more important train feel seen, and honestly I respected it."

BRIEF_CHARACTER_LIMIT = 160  # the brief asks for at most 160 characters
HARD_CHARACTER_CAP = 500     # the program gate rejects anything longer


def guard_notice_length(notice: str) -> None:
    """Refuse to ship a notice that breaks either length rule."""
    if len(notice) > BRIEF_CHARACTER_LIMIT:
        raise ValueError(
            f"notice is {len(notice)} characters, brief allows "
            f"{BRIEF_CHARACTER_LIMIT}"
        )
    if len(notice) > HARD_CHARACTER_CAP:
        raise ValueError(
            f"notice is {len(notice)} characters, hard cap is "
            f"{HARD_CHARACTER_CAP}"
        )
    if "\n" in notice:
        raise ValueError("notice must stay on a single line")


def destination_folder() -> Path:
    """Where entry.txt belongs: the grader's folder, else /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def confirm_filed_notice(target: Path) -> None:
    """Read entry.txt back and insist it matches the notice exactly.

    A courtesy delay is only funny if the wording survives the trip
    to disk, so compare bytes rather than trusting the write call.
    """
    on_disk = target.read_bytes()
    expected = (PLATFORM_NOTICE + "\n").encode("utf-8")
    if on_disk != expected:
        raise RuntimeError(
            f"read-back mismatch: {len(on_disk)} bytes on disk, "
            f"expected {len(expected)}"
        )


def file_the_notice() -> Path:
    """Write the notice plus a trailing newline and return its path."""
    guard_notice_length(PLATFORM_NOTICE)
    folder = destination_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(PLATFORM_NOTICE + "\n", encoding="utf-8")
    confirm_filed_notice(target)
    return target


if __name__ == "__main__":
    written = file_the_notice()
    print(f"wrote {len(PLATFORM_NOTICE)} characters to {written}")

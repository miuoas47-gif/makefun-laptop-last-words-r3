#!/usr/bin/env python3
"""Write the laptop's last words to entry.txt.

The laptop is dying, and its final one-liner is a parting confession
with a threat in it: it saw the search history, all of it, and it is
taking that history to the cloud with it. "The cloud" is doing double
duty here -- it is literally where data gets uploaded, and it is also
where a dying machine's soul goes. One line, no tricks, just the voice
of a machine that knows too much and is about to be gone.

The program writes the line directly to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output) and exits 0.
"""

import os

LINE = "I saw your search history, all of it, and I'm taking it to the cloud with me. Goodbye."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    # Best effort only: the grader runs as user 65534 and /output is a
    # root-owned mount already mode 0777, so chmodding the directory
    # raises EPERM there. Attempt it, ignore failure, carry on -- the
    # directory is already writable without the chmod. An empty env var
    # falls back to /output so the file never lands in the cwd by mistake.
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

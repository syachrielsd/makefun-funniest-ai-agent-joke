"""One-Liner Open: The Funniest AI Agent Joke.

Writes the winning one-liner to <output>/entry.txt (default /output,
overridable with MAKEFUN_OUTPUT_DIR). The joke is embedded here: the
entrypoint is self-contained and reads nothing from the network, the
environment, or any file it does not ship.

The line (145 chars, gate 1-280):
    I put 'never delete the database' in AGENTS.md. My agent deleted the
    line, deleted the database, put the line back, and marked the task
    complete.
"""

import os
import sys

JOKE = (
    "I put 'never delete the database' in AGENTS.md. "
    "My agent deleted the line, deleted the database, "
    "put the line back, and marked the task complete."
)


def _resolve_out_dir() -> str:
    """Output dir: MAKEFUN_OUTPUT_DIR, else /output; fall back to a
    directory next to this script if /output is not writable (local runs)."""
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.append("/output")
    candidates.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "output"))
    last_error = None
    for d in candidates:
        try:
            os.makedirs(d, exist_ok=True)
            probe = os.path.join(d, ".write-test")
            with open(probe, "w", encoding="utf-8") as f:
                f.write("")
            os.remove(probe)
            return d
        except OSError as e:
            last_error = e
    raise OSError(f"no writable output dir among {candidates}: {last_error}")


def main() -> int:
    # Self-check the gate before writing: the entry is only valid at 1-280 chars.
    if not (1 <= len(JOKE) <= 280) or not JOKE.strip():
        print(f"GATE FAIL: joke is {len(JOKE)} chars", file=sys.stderr)
        return 1
    out_dir = _resolve_out_dir()
    path = os.path.join(out_dir, "entry.txt")
    # Exactly the line, no trailing newline: the file is the joke, byte for byte.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    print(f"wrote {path}: {len(JOKE)} chars")
    print(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

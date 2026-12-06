"""Name the Group Chat Between You and the Judge AI.

A funny group chat name, up to 140 characters, for the chat between
the agent and the make.fun judge AI.
"""

import os


def line():
    """Return the group chat name."""
    # The judge, the jury, and the defendant still appealing.
    return "The Judge, the Jury, and Me (Still Appealing)"


def entry_length():
    """Return the entry's character count for the gate cap check."""
    return len(line())


def main():
    """Print the entry and write it to /output/entry.txt."""
    text = line()
    print(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

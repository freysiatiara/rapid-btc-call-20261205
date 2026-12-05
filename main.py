"""Rapid BTC Call Sprint entry: writes the winning one-line BTC price call."""

import os

LINE = "BTC bounces to $48,000 within 72 hours \u2014 the $42,000 low was a liquidation flush, not a trend change, and buyers defend $44,000."


def resolve_output_path():
    entry_output = os.environ.get("ENTRY_OUTPUT")
    if entry_output:
        return entry_output
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        out_dir = os.environ.get(var)
        if out_dir:
            return os.path.join(out_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main():
    path = resolve_output_path()
    # Validation guard: the entry line must be a single clean UTF-8 line.
    if not (1 <= len(LINE) <= 160):
        raise ValueError("entry line length out of range: %d" % len(LINE))
    if LINE.strip() != LINE:
        raise ValueError("entry line has leading/trailing whitespace")
    LINE.encode("utf-8")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

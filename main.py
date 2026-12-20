"""ExcuseLab listing entry.

Writes one fixed App Store style listing: tagline benefit first, a
scannable bullet feature list (live delays, calendar standup, matching
timestamp with route screenshot, tone slider), then the download close.
Fixed string, so every run is byte-identical.
"""

import os

TAGLINE = "ExcuseLab — boss-ready late excuses in 4 seconds."
FEATURES = [
    "Live traffic and train delays",
    "Your 9:03 standup from calendar",
    "Matching timestamp, route screenshot attached",
    "Tone slider, apologetic to deadpan",
]
CLOSE = "Preview, tap send, arrive forgiven. Download before Monday's commute."

TEXT = TAGLINE + " " + " ".join("• " + item for item in FEATURES) + ". " + CLOSE

assert 1 <= len(TEXT) <= 500, len(TEXT)
assert TEXT.strip(), "entry must not be only white space"


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()

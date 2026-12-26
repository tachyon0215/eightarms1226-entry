"""Eight Arms, One Ramen Pot — copy the entry illustration to the output.

The picture: a deadpan octopus chef in a hachimaki runs a rush-hour ramen
counter, each tentacle on a different station (noodle lift, broth ladle,
egg, nori, scallions, chili oil, bowl slide, ticket stamp) under a wall
of order tickets. 1024x1024 PNG, under the 1 MiB gate.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    src = Path(__file__).resolve().parent / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")


if __name__ == "__main__":
    main()

"""Check the released inventory without downloading RGB arrays."""
import argparse
import csv
import io
from collections import Counter
from pathlib import Path
from urllib.request import urlopen

RELATIVE = "grain-challenge/data/Grain-Data-RGB.csv"
REMOTE = ("https://raw.githubusercontent.com/lllllllllLLLLLR/grain-classification-calibration/"
          "97b793b4bd29f27d87831dc014a27590b27cccba/" + RELATIVE)


def audit(stream):
    ids, files, years, varieties = set(), set(), Counter(), Counter()
    for line, row in enumerate(csv.DictReader(stream), 2):
        sample, name = row["grainID"], row["filename"]
        if not sample or sample in ids or not name.endswith(".npz") or name in files:
            raise ValueError(f"Invalid or duplicate sample at line {line}")
        ids.add(sample)
        files.add(name)
        years[row["year"]] += 1
        varieties[row["varietyNumber"]] += 1
    print(len(ids), "unique grains", dict(years), "varieties", dict(sorted(varieties.items())))
    if years != {"2020": 13611, "2021": 13271} or len(varieties) != 8:
        raise ValueError("Inventory differs from the published snapshot")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--remote", action="store_true", help="Stream the pinned CSV from GitHub")
    args = parser.parse_args()
    with (urlopen(REMOTE, timeout=30) if args.remote else
          (Path(__file__).parent / RELATIVE).open("rb")) as source:
        audit(io.TextIOWrapper(source, encoding="utf-8-sig", newline=""))

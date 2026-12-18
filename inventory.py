
import argparse

import csv

from pathlib import Path

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    if not args.folder.is_dir():
        parser.error(f"{args.folder} folder does not exist")

    files = sorted(args.folder.glob("*.sas"))
    with Path("inventory.csv").open("w", newline="", encoding="utf-8") as output:
        writer = csv.writer(output)
        writer.writerow(["file", "status"])
        for path in files:
            writer.writerow([path.name, "needs_review"])
    print(f"Found {len(files)} SAS files.")

if __name__ == "__main__":
    main()
        
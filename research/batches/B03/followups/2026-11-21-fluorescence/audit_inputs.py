"""Usage: python audit_inputs.py UV_R.csv SupplementaryInformation.pdf"""
import argparse
import csv
import json
import re
import subprocess
from collections import Counter


def audit_data(filename):
    with open(filename, encoding="utf-8-sig", newline="") as source:
        rows = [{key.strip(): value.strip() for key, value in row.items()}
                for row in csv.DictReader(source)]
    missing_top = [r for r in rows if not r["Top"]]
    return {
        "rows": len(rows),
        "distinct_ids": len({r["ID"] for r in rows if r["ID"]}),
        "sex": Counter(r["Sex"] for r in rows),
        "habitat": Counter(r["Habitat"] for r in rows),
        "groups": Counter(r["Species"] + "/" + r["Habitat"] for r in rows),
        "side_records": sum(bool(r["Sides"]) for r in rows),
        "top_records": sum(bool(r["Top"]) for r in rows),
        "same_missing_top_and_area": all(bool(r["Top"]) == bool(r["TA"]) for r in rows),
        "missing_top_groups": Counter(r["Species"] + "/" + r["Sex"] for r in missing_top),
    }


def audit_specimen_labels(filename):
    layout = subprocess.check_output(["pdftotext", "-layout", filename, "-"], text=True)
    table = layout.split("Table S4.", 1)[1].split("Table S5.", 1)[0]
    labels = []
    lines = table.splitlines()
    wrapped_labels = []
    for index, line in enumerate(lines):
        if "left side" not in line:
            continue
        label = re.search(r"(?:ZSM\s+\d+/\s*\d+|MRSN\s+R\d+|1044\?)", line)
        if label is None:
            raise ValueError("A left-side row has no recognized collection label.")
        value = re.sub(r"/\s+", "/", " ".join(label[0].split()))
        preceding_line = lines[index - 1].strip() if index else ""
        if re.fullmatch(r"(?:ZSM|MRSN)\s+\S+", preceding_line):
            value = preceding_line + " | " + value
            wrapped_labels.append(value)
        labels.append(value)
    counts = Counter(labels)
    return {
        "left_rows": len(labels),
        "right_rows": table.count("right side"),
        "distinct_printed_collection_cells": len(counts),
        "wrapped_collection_cells": wrapped_labels,
        "recurring_labels": {label: n for label, n in counts.items() if n > 1},
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    parser.add_argument("supplement_pdf")
    args = parser.parse_args()
    print(json.dumps({"S-B03-024": audit_data(args.csv_file),
                      "S-B03-008": audit_specimen_labels(args.supplement_pdf)},
                     ensure_ascii=False, indent=2, sort_keys=True))

"""Read selected public Kim2021 source-data workbooks without modifying them.

Usage: python recheck_source_data.py /path/to/downloaded/workbooks
Expected names are Kim2021-<Figshare file ID>.xlsx. Prints derived checks only.
The original workbooks are intentionally not distributed with this repository.
This program does not reproduce the authors' unidentified processing procedure.
"""
import hashlib
import json
from pathlib import Path
import statistics
import sys
import xml.etree.ElementTree as ET
import zipfile

NS = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
FILES = {
    "28596783": "ac836ea676135cd50c73c08594814912",
    "28596798": "60669e8154f8577d8b7bd11869f0903e",
    "28596831": "f54fadab1120b546394fad9e1c6b8e64",
}


def first_sheet(path):
    with zipfile.ZipFile(path) as archive:
        shared = []
        if "xl/sharedStrings.xml" in archive.namelist():
            root = ET.fromstring(archive.read("xl/sharedStrings.xml"))
            shared = ["".join(x.itertext()) for x in root.findall("s:si", NS)]
        root = ET.fromstring(archive.read("xl/worksheets/sheet1.xml"))
        cells = {}
        for cell in root.findall(".//s:sheetData/s:row/s:c", NS):
            value = cell.find("s:v", NS)
            if cell.get("t") == "inlineStr":
                cells[cell.get("r")] = "".join(cell.find("s:is", NS).itertext())
            elif value is not None and value.text is not None:
                cells[cell.get("r")] = (
                    shared[int(value.text)] if cell.get("t") == "s" else float(value.text)
                )
        return cells


def threshold(cells, column, target, start, stop):
    points = [(r, cells[f"A{r}"], cells[f"{column}{r}"]) for r in range(start, stop + 1)]
    for a, b in zip(points, points[1:]):
        if a[1] >= 0 and a[2] < target <= b[2]:
            seconds = a[1] + (target - a[2]) * (b[1] - a[1]) / (b[2] - a[2])
            return {"seconds": seconds, "left_cell": f"{column}{a[0]}",
                    "right_cell": f"{column}{b[0]}", "target_C": target}
    return {"seconds": None, "target_C": target,
            "reason": "保存された時系列内では指定温度への最初の上昇交差を確認できない。"}


def analyze(folder):
    checks, sheets = [], {}
    for file_id, expected_md5 in FILES.items():
        path = folder / f"Kim2021-{file_id}.xlsx"
        raw = path.read_bytes()
        checksum = hashlib.md5(raw).hexdigest()
        if checksum != expected_md5:
            raise ValueError(f"Unexpected public source-data version: {path.name}")
        checks.append({"file_id": int(file_id), "bytes": len(raw), "md5": checksum,
                       "md5_matches_public_metadata": True,
                       "sha256": hashlib.sha256(raw).hexdigest()})
        sheets[file_id] = first_sheet(path)
    fig2 = []
    for col, color, control, target in [
        ("B", "Blue", "active", 36), ("C", "Blue", "passive", 36),
        ("D", "Green", "active", 28), ("E", "Green", "passive", 28),
        ("F", "Red", "active", 25.5), ("G", "Red", "passive", 25.5),
    ]:
        fig2.append({"column": col, "color_from_header": color, "control": control,
                     **threshold(sheets["28596783"], col, target, 3, 37)})
    fig5 = []
    reported = {-5: [0.51, 0.51, 0.57], 5: [0.49, 0.49, 0.50], 15: [0.46, 0.48, 0.48]}
    for i, col in enumerate("BCDEFGHIJ"):
        ambient, color = [-5, 5, 15][i // 3], ["Red", "Green", "Blue"][i % 3]
        calc = threshold(sheets["28596798"], col, [25.5, 28, 36][i % 3], 3, 97)
        fig5.append({"column": col, "ambient_C": ambient, "color": color,
                     "reported_in_S5d_s": reported[ambient][i % 3], **calc})
    fig23 = []
    for col, color in zip("BCD", ["Red", "Green", "Blue"]):
        values = [sheets["28596831"][f"{col}{r}"] for r in range(2, 103)]
        fig23.append({"column": col, "color_from_S23_figure_order": color,
                      "saved_rows": len(values), "mean_C": statistics.mean(values),
                      "sample_sd_C": statistics.stdev(values),
                      "population_sd_C": statistics.pstdev(values),
                      "min_C": min(values), "max_C": max(values)})
    return {"dataset_doi": "10.6084/m9.figshare.14853753.v1", "version": 1,
            "method": "指定温度を初めて上回る隣接2点間を直線補間。著者の特性時間算出手順を再現したものではない。",
            "nominal_targets_source": "Supplementary Note 2 p.9: R25.5/G28/B36 Celsius",
            "Fig2a_target_assumption": "25.5/28/36°Cは補足Note 2の低温追加試験の目標値。Fig.2aにも同じ設定が使われたとは未確認であり、同値を仮に当てはめた探索的計算。青の保存末尾は約40°Cのため、同じ目標の再現試験とは呼ばない。",
            "file_checks": checks, "Fig2a": fig2, "S5": fig5, "S23": fig23,
            "S23_cycle_coordinates": {"first": 0, "last": 1000, "step": 10, "rows": 101},
            "limitations": ["3ファイル内の指定3シートのみを数値照合。全20ファイルの再解析ではない。",
                            "保存点数、反復回数、独立した装置数を区別。独立製作台数は未確定。",
                            "温度応答、色の完全定着、模様認識、検知されにくさを同じ指標にしない。"]}


if __name__ == "__main__":
    print(json.dumps(analyze(Path(sys.argv[1])), ensure_ascii=False, indent=2))

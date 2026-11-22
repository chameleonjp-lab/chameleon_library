#!/usr/bin/env python3
"""Read primary files supplied by the reader; write derived checks, never originals.

Requires PyMuPDF and openpyxl. The source files are not distributed by this repo.
Run: python recalculate.py --source-dir /path/to/downloads --output calculations.json
This checks arithmetic and data interpretation, not scientific acceptance.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import re
import statistics


def digest(path, algorithm="sha256"):
    return hashlib.new(algorithm, path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    import fitz
    import openpyxl

    source = args.source_dir.resolve()
    result = {
        "scope": "原著の必要箇所からの自作検算。著者解析の完全再現・独立実験ではない。",
        "edition_cutoff": "2026-11-20",
        "scientific_acceptance": False,
        "source_files": [],
    }
    expected_md5 = {
        "fig2.xlsx": "ac836ea676135cd50c73c08594814912",
        "figs5.xlsx": "60669e8154f8577d8b7bd11869f0903e",
        "figs22.xlsx": "0247d595611a30ac1bb73574c27929e9",
        "figs23.xlsx": "f54fadab1120b546394fad9e1c6b8e64",
    }
    metadata = json.loads((source / "figshare14853753.json").read_text())
    files = metadata["files"]
    identifiers = {"fig2.xlsx": 28596783, "figs5.xlsx": 28596798,
                   "figs22.xlsx": 28596828, "figs23.xlsx": 28596831}
    for name, expected in expected_md5.items():
        path = source / name
        match = next(item for item in files if item["id"] == identifiers[name])
        actual = digest(path, "md5")
        assert actual == expected == match["computed_md5"], (name, actual)
        result["source_files"].append({
            "local_work_name": name, "publisher_name": match["name"],
            "file_id": match["id"], "source_id": "S-B18-009",
            "url": match["download_url"], "bytes": path.stat().st_size,
            "sha256": digest(path), "md5": actual, "publisher_md5_matches": True,
            "redistributed": False,
        })

    # de Groot 2004, p.768 Discussion. These are stated assumptions, not raw trials.
    energy = 0.5 * 0.004 * 6.0 ** 2
    result["deGroot2004_energy"] = {
        "source_id": "S-B05-001", "location": "Discussion §5, pp.768–769",
        "inputs": {"tongue_kg": .004, "velocity_m_s": 6.0,
                   "muscle_kg": .002, "preparation_s": .2},
        "kinetic_energy_J": energy,
        "average_power_W_kg_if_all_energy_stored": energy / .2 / .002,
        "average_power_W_kg_if_80_percent_stored": .8 * energy / .2 / .002,
        "limitation": "72 mJ、180および144 W/kgは仮定に基づく算術。ピーク出力、直接測った筋出力、成功率ではない。",
    }

    # Anderson 2016 Table S1: read 55 rows, publish only totals and two needed IDs.
    with fitz.open(source / "anderson2016-supp.pdf") as pdf:
        lines = [x.strip() for i in (1, 2) for x in pdf[i].get_text().splitlines()]
    rows = []
    for i, value in enumerate(lines):
        if value not in {"♂", "♀"}:
            continue
        fields = [float(s.replace(",", "")) for s in lines[i + 1:i + 9]]
        rows.append({"individual": lines[i - 1], "sex": value, "n": int(fields[0]),
                     "svl_mm": fields[1], "jaw_mm": fields[2],
                     "distance_mm": fields[3], "duration_ms": fields[4],
                     "velocity_m_s": fields[5], "acceleration_m_s2": fields[6],
                     "power_W_kg": fields[7]})
    assert len(rows) == 55 and sum(row["n"] for row in rows) == 279
    spinosus = next(row for row in rows if row["individual"] == "spinosus02")
    fastest = max(rows, key=lambda row: row["velocity_m_s"])
    highest_acc = max(rows, key=lambda row: row["acceleration_m_s2"])
    assert fastest["individual"] == "Brev01" and highest_acc["individual"] == "spinosus02"
    result["anderson2016_table_s1"] = {
        "source_ids": ["S-B05-003", "S-B05-021"], "location": "Supplement pp.2–3 Table S1",
        "individuals": len(rows), "sum_individual_trials": sum(row["n"] for row in rows),
        "trial_range_per_individual": [min(row["n"] for row in rows), max(row["n"] for row in rows)],
        "mean_trials_per_individual": statistics.mean(row["n"] for row in rows),
        "highest_acceleration_individual": spinosus,
        "highest_velocity_individual": fastest,
        "spinosus02_distance_over_svl": spinosus["distance_mm"] / spinosus["svl_mm"],
        "invalid_peak_product_example_W_kg": spinosus["velocity_m_s"] * spinosus["acceleration_m_s2"] * 2,
        "limitation": "各列は個体内の全採用試行から選んだ最大値（時間は最短）。別の列の極値を掛け合わせても同時刻の出力は再現できない。279は採用採食記録であり全試行の成功率分母ではない。",
    }

    # Brau 2016 Eq.(1): central-value check only; no uncertainty propagation.
    gamma, rho, radius, hs, vc = .070, 7795, .00175, .000025, .00658
    viscosity = .014 * gamma / vc * math.sin(math.radians(10)) ** 1.6 * (rho * 9.81 * radius ** 2 / gamma) ** 1.35 * math.sqrt(radius / hs)
    angle_factor = math.cos(math.radians(45)) ** (7 / 3)
    result["brau2016_model"] = {
        "source_ids": ["S-B05-005", "S-B05-020"],
        "location": "Main Eq.(1), Fig.1; Supplement §I p.1; §VII.C Eq.(16) p.5; §VII.F Eq.(23) p.7",
        "rolling_bead_inputs_SI": {"Cv": .014, "surface_tension_N_m": gamma,
            "density_kg_m3": rho, "radius_m": radius, "film_thickness_m": hs,
            "speed_m_s": vc, "slope_deg": 10, "alpha": 1.6, "beta": 1.35, "g_m_s2": 9.81},
        "viscosity_central_value_Pa_s": viscosity,
        "published_viscosity_Pa_s": .4,
        "published_uncertainty_Pa_s": .1,
        "assumed_initial_tongue_layer_um": 2 * hs * 1e6,
        "model_mass_ratio_if_contact_area_halved_others_fixed": .5 ** 4,
        "angle_deg": 45,
        "model_cube_root_volume_ratio": angle_factor,
        "model_volume_ratio": angle_factor ** 3,
        "limitation": "厚さは採取膜から舌側へ2倍と仮定。中心値だけの代入は誤差評価の再現ではない。面積・角度の比はモデルの予測で、生体の最大捕食質量や成功率を測定した結果ではない。",
    }

    result["herrel2000_table1"] = {
        "source_id": "S-B05-004", "location": "p.3261 Table 1 / Fig.8",
        "n_by_condition": {"open_unstimulated": [5, 7, 5],
            "open_stimulated": [5, 7, 7], "closed_stimulated": [5, 6, 9]},
        "sum_table_n": 56, "animals": 3,
        "limitation": "表の反復数を足した値。本文F検定の誤差自由度45との対応は未解決。独立個体数56として扱わない。",
    }

    # Hatakeyama 2013: necessary denominator check; do not pool heterogeneous rates.
    target_rows = [
        ("flat_aluminium", 10, 10), ("flat_plastic_with_hole", 5, 10),
        ("flat_paper", 10, 10), ("flat_rubber_0.1mm", 10, 10),
        ("flat_rubber_1.2mm", 9, 10),
        ("convex_R16mm", 0, 5), ("convex_R17mm", 0, 5),
        ("convex_R18mm", 4, 10), ("convex_R19mm", 10, 10),
        ("concave_R16mm", 0, 5), ("concave_R17mm", 2, 10),
        ("concave_R18mm", 8, 10), ("concave_R19mm", 10, 10),
    ]
    result["hatakeyama2013"] = {
        "source_id": "S-B18-001", "location": "pp.3–4 Figs 4–5",
        "target_conditions": [{"condition": c, "successes": s, "trials": n} for c, s, n in target_rows],
        "condition_count": len(target_rows), "sum_trials": sum(n for _, _, n in target_rows),
        "sum_successes": sum(s for _, s, _ in target_rows),
        "pooled_success_rate": None,
        "example_target_mass_g": 16, "tip_mass_g": 1.55,
        "example_target_to_tip_mass_ratio": 16 / 1.55,
        "limitation": "各材質・曲率は別条件。総和から装置全体の代表成功率を作らない。1.55 gは先端の質量で、装置全体の質量ではない。",
    }
    result["chou2015"] = {
        "source_ids": ["S-B18-002", "S-B18-003"],
        "location": "Main Fig.4; Supplement Fig.2 p.1",
        "red_response_time_ratio_20_to_0_percent_strain": 3.1 / 1.4,
        "blue_response_time_ratio_20_to_0_percent_strain": 1.7 / 1.2,
        "approx_sensor_test_minutes_for_300_cycles": 300 * 2,
        "limitation": "応答は色部品、反復は圧力センサー。300回超・約2分/回からの概算は色変化全体の反復耐久時間ではない。",
    }
    result["dong2019"] = {
        "source_id": "S-B18-004", "location": "Fig.2i p.9920; constraint / about23% prose p.9922",
        "conventional_mm": [30.48, 25.23], "prototype_mm": [33.61, 33.89],
        "conventional_change_pct_from_initial": (25.23 - 30.48) / 30.48 * 100,
        "prototype_change_pct_from_initial": (33.89 - 33.61) / 33.61 * 100,
        "limitation": "図に印刷された一方向の長さで再計算。元測定、面積、3次元体積ではない。本文約23%との違いは未解決。2枚のシャーレで面外変形を制限。",
    }

    s23 = openpyxl.load_workbook(source / "figs23.xlsx", read_only=True, data_only=True)["fig.s23"]
    data23 = list(s23.iter_rows(min_row=2, min_col=1, max_col=4, values_only=True))
    assert len(data23) == 101 and [r[0] for r in data23] == list(range(0, 1001, 10))
    result["kim2021_on_off"] = {
        "source_ids": ["S-B18-007", "S-B18-009"],
        "location": "Supplement Fig.23 p.35; fIgure S23_Data.xlsx fig.s23!A2:D102",
        "rows": len(data23), "cycles": [0, 1000], "sampling_step_cycles": 10,
        "series": [{"colour": colour, "mean_C": statistics.mean(r[c] for r in data23),
                    "sample_sd_C": statistics.stdev(r[c] for r in data23),
                    "population_sd_C": statistics.pstdev(r[c] for r in data23)}
                   for c, colour in enumerate(("red", "green", "blue"), 1)],
        "published_sd_C": [.04, .05, .07],
        "limitation": "101点の全行から計算。図の表示・著者の行選択・丸め方は不明。1000個の独立装置ではない。",
    }
    wb2 = openpyxl.load_workbook(source / "fig2.xlsx", read_only=True, data_only=True)
    d2 = list(wb2["Fig.2d"].iter_rows(min_row=3, max_col=4, values_only=True))
    result["kim2021_bending"] = {
        "source_ids": ["S-B18-006", "S-B18-009"], "location": "Main Fig.2d; FIgure 2_Data.xlsx Fig.2d!A3:D6009",
        "data_rows": len(d2), "cycle_first": d2[0][0], "cycle_last": d2[-1][0],
        "noninteger_cycle_values": sum(float(r[0]) != int(r[0]) for r in d2),
        "limitation": "曲げ中の抵抗系列。Fig.23のオン・オフ温度反復と異なる。列見出しΔR/R0と初期1の物理的解釈は著者手順で確認するまで変更しない。",
    }
    s22 = openpyxl.load_workbook(source / "figs22.xlsx", read_only=True, data_only=True)["fig.s22c"]
    data22 = list(s22.iter_rows(min_row=4, max_col=7, values_only=True))
    selected = []
    for excel_row in (9, 11, 14, 19):
        row = data22[excel_row - 4]
        selected.append({"excel_row": excel_row, "frequency_Hz": row[0],
                         "normalised_amplitude_by_layer": dict(zip(("1", "2", "4", "8", "16", "32"), row[1:]))})
    result["kim2021_simulation_s22"] = {
        "source_ids": ["S-B18-007", "S-B18-009"],
        "location": "Supplement Note5 pp.31–33, Fig.22 p.32; fIgure S22_Data.xlsx fig.s22c!A4:G19",
        "kind": "数値シミュレーションの公開出力。装置の実測ではない。",
        "row_count": len(data22), "frequency_range_Hz": [data22[0][0], data22[-1][0]],
        "normalisation": "各層数について0.1 Hzの振幅を1とする。",
        "model_conditions": {"heat_source_W_m3_amplitude": 1.0e10,
            "convective_coefficient_W_m2_K": 30, "layers": [1, 2, 4, 8, 16, 32],
            "nanowire_layer_thermal_mass_and_conductivity": "体積が小さいため無視",
            "measurement_position": "最上部境界の中央の温度"},
        "selected_rows": selected,
        "limitation": "30 Hzは公開表の離散点にないため、その値を再現したとはしない。0.5は振幅比であり、擬装の成功率でも検知率でもない。",
    }
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"output": str(args.output), "checks": len(result) - 4,
                      "anderson_n": sum(row["n"] for row in rows),
                      "viscosity_Pa_s": viscosity, "table_s23_rows": len(data23)}, ensure_ascii=False))


if __name__ == "__main__":
    main()

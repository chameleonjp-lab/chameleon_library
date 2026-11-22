#!/usr/bin/env python3
"""Independent, read-only-by-default checks of the other AI's frozen manuscript.

This code was written by /root/color_vision, separately from the manuscript
author's recalculate.py. Original articles and xlsx files remain outside git.
Use the primary runtime Python (openpyxl) and --output to save derived results.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import statistics
import subprocess
from pathlib import Path

import openpyxl


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[6])
    parser.add_argument("--source-cache", type=Path,
                        default=Path('/workspace/scratch/357785cfe153/tongue-applications-source-work'))
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    repo, cache = args.repo.resolve(), args.source_cache.resolve()
    peer = repo / 'research/batches/B19/followups/2026-11-22-main-recovery-tongue-applications'
    manifest_path = peer / 'initial-manifest.json'
    manifest = json.loads(manifest_path.read_text())
    frozen = peer / 'drafts/v0.1-initial'
    file_checks = [{
        'path': entry['frozen_path'],
        'sha256': sha(repo / entry['frozen_path']),
        'matches_manifest': sha(repo / entry['frozen_path']) == entry['sha256'],
    } for entry in manifest['files']]
    paragraphs = json.loads((frozen / 'paragraph-map.json').read_text())['paragraphs']
    body_counts = {
        chapter: sum(len(re.sub(r'\s+', '', p['text'])) for p in paragraphs if p['chapter_id'] == chapter)
        for chapter in ('CH10', 'CH30')
    }
    text_matches = all(p['text'] in (frozen / (p['chapter_id'] + '-additions.md')).read_text()
                       for p in paragraphs)

    # Extract the original two-page individual table, not the author's JSON.
    original_table = subprocess.check_output([
        'pdftotext', '-f', '2', '-l', '3', '-layout',
        str(cache / 'anderson2016-supp.pdf'), '-'], text=True)
    animal_rows = []
    for line in original_table.splitlines():
        match = re.search(r'([\w.]+\d+)\s+([♂♀])\s+(\d+)\s+([\d.]+)', line)
        if match:
            animal_rows.append({'individual': match[1], 'sex': match[2],
                                'feeding_count': int(match[3]), 'svl_mm': float(match[4])})

    wb = openpyxl.load_workbook(cache / 'figs23.xlsx', data_only=True, read_only=True)
    rows = list(wb['fig.s23'].iter_rows(min_row=2, max_row=102, min_col=1, max_col=4, values_only=True))
    cycles = [row[0] for row in rows]
    temp_series = []
    for col, colour in enumerate(('red', 'green', 'blue'), start=1):
        values = [float(row[col]) for row in rows]
        temp_series.append({'colour': colour, 'n': len(values), 'mean_C': statistics.mean(values),
                            'sample_sd_C': statistics.stdev(values),
                            'population_sd_C': statistics.pstdev(values)})
    wb.close()
    wb = openpyxl.load_workbook(cache / 'figs22.xlsx', data_only=True, read_only=True)
    sheet = wb['fig.s22c']
    selected_rows = []
    for row_number in (11, 14):
        row = next(sheet.iter_rows(min_row=row_number, max_row=row_number,
                                   min_col=1, max_col=7, values_only=True))
        selected_rows.append({'excel_row': row_number, 'frequency_Hz': row[0],
                              'amplitudes_by_layers': dict(zip(('1', '2', '4', '8', '16', '32'), row[1:]))})
    wb.close()
    # Values below were read by the reviewer from the original figures/equations.
    trial_denominators = [10, 10, 10, 10, 10, 5, 5, 10, 10, 5, 10, 10, 10]
    successes = [10, 5, 10, 10, 9, 0, 0, 4, 10, 0, 2, 8, 10]
    angle = math.radians(45)
    raw_files = ['degroot2004.pdf', 'anderson2016.pdf', 'anderson2016-supp.pdf',
                 'brau2016.pdf', 'brau2016-supp.pdf', 'herrel2000.pdf', 'herrel2001.pdf',
                 'so1992.pdf', 'suction2013.pdf', 'chou2015.pdf', 'chou2015-supp.pdf',
                 'dong2019.pdf', 'kim2021.xml', '41467_2021_24916_MOESM1_ESM.pdf',
                 'figs23.xlsx', 'figs22.xlsx', 'fig2.xlsx']
    result = {
        'reviewer': '/root/color_vision', 'author': '/root/tongue_applications',
        'independent_of_author_code': True,
        'scope': '凍結初稿の照合と原著の選択した数値を別コードで検算。全データ・全モデルの再解析ではない。',
        'scientific_acceptance': False, 'chapter_acceptance': False,
        'target_manifest': str(manifest_path.relative_to(repo)),
        'target_manifest_sha256': sha(manifest_path),
        'frozen_files': file_checks,
        'paragraph_count': len(paragraphs), 'all_paragraphs_verbatim': text_matches,
        'body_characters_excluding_whitespace': body_counts,
        'raw_source_files': [{'path': str(cache / name), 'sha256': sha(cache / name),
                              'bytes': (cache / name).stat().st_size, 'redistributed': False}
                             for name in raw_files],
        'deGroot2004_energy': {
            'source': 'S-B05-001 DOI 10.1098/rspb.2003.2637 §4c / Fig.6',
            'kinetic_energy_J': 0.5 * 0.004 * 6**2,
            'average_power_W_kg_all_energy': 0.5 * 0.004 * 6**2 / 0.2 / 0.002,
            'average_power_W_kg_80_percent': 0.8 * 0.5 * 0.004 * 6**2 / 0.2 / 0.002,
        },
        'anderson2016_supplement_table_S1': {
            'source': 'S-B05-021 DOI 10.1038/srep18625 pp.2–3 Table S1',
            'individuals': len(animal_rows), 'feedings': sum(r['feeding_count'] for r in animal_rows),
            'minimum_feedings': min(r['feeding_count'] for r in animal_rows),
            'maximum_feedings': max(r['feeding_count'] for r in animal_rows),
            'rows': animal_rows, 'spinosus02_projection_to_svl': 116 / 47,
        },
        'brau2016_equations': {
            'source': 'S-B05-020 DOI 10.1038/nphys3795 Supplement Eq.16 p.5 / Eq.23 p.7',
            'area_half_mass_ratio_other_inputs_fixed': (0.5)**4,
            'angle_45deg_cube_root_volume_ratio': math.cos(angle)**(7 / 3),
            'angle_45deg_volume_ratio': math.cos(angle)**7,
            'scope_limit': '式の比の代入。生体の捕獲実験、誤差伝播、モデル全体の再解析ではない。',
        },
        'herrel2000_table1': {'source': 'S-B05-004 DOI 10.1242/jeb.203.21.3255 p.3261',
                             'trial_cells': [5, 7, 5, 5, 7, 7, 5, 6, 9],
                             'sum_trials': sum([5, 7, 5, 5, 7, 7, 5, 6, 9]),
                             'reported_error_df': 45, 'discrepancy_resolved': False},
        'hatakeyama2013_figure5': {
            'source': 'S-B18-001 DOI 10.1299/jsmermd.2013._1A2-A12_1 p.4 Fig.5',
            'condition_count': len(trial_denominators), 'trial_denominators': trial_denominators,
            'successes': successes, 'sum_trials': sum(trial_denominators),
            'sum_successes': sum(successes), 'target_to_tip_mass_ratio': 16 / 1.55,
            'pooled_rate_used': False,
        },
        'chou2015_component_time_ratios': {
            'source': 'S-B18-002 DOI 10.1038/ncomms9011 Fig.4c–d',
            'red': 3.1 / 1.4, 'blue': 1.7 / 1.2,
            'scope_limit': '色変化部品の時間。統合回路全体の反応時間ではない。',
        },
        'dong2019_figure2i': {
            'source': 'S-B18-004 DOI 10.1021/acsnano.9b04231 p.9920 Fig.2i',
            'conventional_mm': [30.48, 25.23], 'prototype_mm': [33.61, 33.89],
            'conventional_length_change_percent': 100 * (25.23 / 30.48 - 1),
            'prototype_length_change_percent': 100 * (33.89 / 33.61 - 1),
            'scope_limit': '図上に記された長さからの計算。原計測・面積・体積を再現したとはしない。',
        },
        'kim2021_on_off_source_table': {
            'source': 'S-B18-009 DOI 10.6084/m9.figshare.14853753.v1 figs23.xlsx fig.s23 A2:D102',
            'row_count': len(rows), 'cycle_range': [min(cycles), max(cycles)],
            'cycle_step_set': sorted({b-a for a,b in zip(cycles, cycles[1:])}),
            'series': temp_series,
        },
        'kim2021_simulation_source_table': {
            'source': 'S-B18-009 DOI 10.6084/m9.figshare.14853753.v1 figs22.xlsx fig.s22c',
            'selected_rows': selected_rows, 'is_physical_experiment': False,
        },
    }
    rendered = json.dumps(result, ensure_ascii=False, indent=2) + '\n'
    if args.output:
        args.output.write_text(rendered)
    else:
        print(rendered, end='')


if __name__ == '__main__':
    main()

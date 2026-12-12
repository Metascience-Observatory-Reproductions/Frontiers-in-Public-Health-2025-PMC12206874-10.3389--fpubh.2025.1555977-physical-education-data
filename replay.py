"""Regenerate both supplementary datasets of Tan et al. 2025 (Front. Public Health 13:1555977)
with NumPy's legacy global generator, np.random.seed(42), and compare every cell.

Inputs:  extracted_dataset.csv  (transcription of Codes/Extracted Dataset.xlsx, Sheet1)
         augmented_dataset.csv  (transcription of Codes/Augmented_Dataset.xlsx, Sheet1)
Output:  compare.csv  (file, sheet_row, cell, column, published, generated, diff)

A cell is reproduced when
  - Extracted Dataset: integers and labels are equal; decimals equal np.round(draw, d), where d is
    the number of decimals the column is printed with (BMI, Caloric_Expenditure, Weekly_PE_Time: 1;
    Facility_Utilization_Rate: 2);
  - Augmented_Dataset: integers and labels are equal; decimals, stored by Excel as full doubles,
    agree with the draw to 15 significant digits (Excel's own precision).
Exits non-zero if any cell is not reproduced.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def extracted_dataset():
    """Codes/Extracted Dataset.xlsx: 2700 rows, drawn in column order after seed(42)."""
    n = 2700
    np.random.seed(42)
    g = {}
    g['Age'] = np.random.randint(6, 18, n)
    g['Gender'] = np.random.choice(['Male', 'Female'], n)
    g['BMI'] = np.random.uniform(15, 35, n)
    g['Fitness_Score'] = np.random.randint(50, 120, n)
    g['Resting_Heart_Rate'] = np.random.randint(50, 100, n)
    g['Caloric_Expenditure'] = np.random.uniform(100, 500, n)
    g['Weekly_PE_Time'] = np.random.uniform(1, 10, n)
    g['Activity_Distribution'] = np.random.choice(['Aerobic', 'Strength', 'Team Sports', 'Mixed'], n)
    g['Activity_Intensity'] = np.random.choice(['Low', 'Moderate', 'Vigorous'], n)
    g['Session_Frequency'] = np.random.randint(1, 6, n)
    g['Facility_Utilization_Rate'] = np.random.uniform(0.5, 1.0, n)
    return g


def augmented_dataset():
    """Codes/Augmented_Dataset.xlsx: 5800 rows, drawn in column order after seed(42)."""
    n = 5800
    np.random.seed(42)
    g = {}
    g['Age'] = np.random.randint(6, 18, n)
    g['Gender'] = np.random.choice(['Male', 'Female'], n)
    g['BMI'] = np.random.uniform(15, 30, n)
    g['RestingHeartRate'] = np.random.uniform(60, 100, n)
    g['CaloricExpenditure'] = np.random.uniform(200, 800, n)
    g['FitnessScore'] = np.random.uniform(0, 100, n)
    g['WeeklyPEHours'] = np.random.uniform(3, 15, n)
    g['ActivityIntensityLevel'] = np.random.choice(['Low', 'Moderate', 'Vigorous'], n)
    g['SessionFrequency'] = np.random.randint(1, 6, n)
    g['FacilityUtilizationRate'] = np.random.uniform(50, 100, n)
    return g


EXTRACTED_DECIMALS = {'BMI': 1, 'Caloric_Expenditure': 1, 'Weekly_PE_Time': 1, 'Facility_Utilization_Rate': 2}
COLS = 'ABCDEFGHIJK'


def fmt_diff(d):
    return '0' if d == 0 else f'{d:.2e}'


def ulps(a, b):
    """Distance between two doubles in units in the last place."""
    ia = np.array(a, dtype=np.float64).view(np.int64)
    ib = np.array(b, dtype=np.float64).view(np.int64)
    return int(abs(int(ia) - int(ib)))


def compare(label, csv_name, gen, decimals):
    rows = list(csv.DictReader(open(HERE / csv_name, encoding='utf-8')))
    out, summary, max_ulp = [], {}, 0
    for i, r in enumerate(rows):
        for j, col in enumerate(gen):
            g = gen[col][i]
            pub_text = r[col]
            if g.dtype.kind in 'US':                       # labels
                ok = pub_text == str(g)
                gen_text, diff = str(g), ''
            elif g.dtype.kind == 'i':                      # integers
                ok = int(pub_text) == int(g)
                gen_text, diff = str(int(g)), fmt_diff(int(pub_text) - int(g))
            else:                                          # decimals
                pub, gv = float(pub_text), float(g)
                if decimals is not None:
                    ok = pub == float(np.round(gv, decimals[col]))
                else:
                    half_unit = 0.5 * 10.0 ** (np.floor(np.log10(abs(gv))) - 14)
                    ok = abs(pub - gv) <= half_unit
                    max_ulp = max(max_ulp, ulps(pub, gv))
                gen_text, diff = repr(gv), fmt_diff(pub - gv)
            k = summary.setdefault(col, [0, 0])
            k[0] += ok
            k[1] += 1
            out.append({'file': label, 'sheet_row': r['sheet_row'], 'cell': f"{COLS[j]}{r['sheet_row']}",
                        'column': col, 'published': pub_text, 'generated': gen_text, 'diff': diff})
    return out, summary, max_ulp


def main():
    all_rows, total_ok, total_n = [], 0, 0
    for label, csv_name, fn, dec in [('Extracted Dataset.xlsx', 'extracted_dataset.csv', extracted_dataset, EXTRACTED_DECIMALS),
                                     ('Augmented_Dataset.xlsx', 'augmented_dataset.csv', augmented_dataset, None)]:
        out, summary, max_ulp = compare(label, csv_name, fn(), dec)
        all_rows += out
        ok = sum(v[0] for v in summary.values())
        n = sum(v[1] for v in summary.values())
        print(f'{label}: {len(out) // len(summary)} rows x {len(summary)} columns')
        for col, (k_ok, k_n) in summary.items():
            print(f'  {col:26s} {k_ok} of {k_n}')
        if dec is None:
            print(f'  largest difference between a stored decimal and its draw: {max_ulp} units in the last place')
        print(f'  {ok} of {n} cells reproduced')
        total_ok += ok
        total_n += n
    with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, list(all_rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(all_rows)
    print(f'\n{total_ok} of {total_n} published cells reproduced by np.random.seed(42).')
    sys.exit(0 if total_ok == total_n else 1)


if __name__ == '__main__':
    main()

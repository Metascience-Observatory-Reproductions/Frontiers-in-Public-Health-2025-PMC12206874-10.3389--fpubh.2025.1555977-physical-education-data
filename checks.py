"""Consistency checks on the two supplementary datasets that need no random-number generator.

Compares the transcribed sheets with what the paper says about its data (section 3.1) and
with the relationships the paper reports (sections 4.1-4.3). NumPy only.
"""

import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def load(name):
    rows = list(csv.DictReader(open(HERE / name, encoding='utf-8')))
    cols = [c for c in rows[0] if c != 'sheet_row']
    out = {}
    for c in cols:
        vals = [r[c] for r in rows]
        try:
            out[c] = np.array([float(v) for v in vals])
        except ValueError:
            out[c] = np.array(vals)
    return out


E = load('extracted_dataset.csv')
A = load('augmented_dataset.csv')
SETS = [('Extracted', E, 'Fitness_Score', 'Session_Frequency', 'Activity_Intensity', 'Weekly_PE_Time'),
        ('Augmented', A, 'FitnessScore', 'SessionFrequency', 'ActivityIntensityLevel', 'WeeklyPEHours')]

n_check = 0


def head(text):
    global n_check
    n_check += 1
    print(f'\n{n_check}. {text}')


head('Size, missing values and duplicate rows (paper 3.1.2-3.1.3: missing values imputed, duplicates excluded)')
for name, d, *_ in SETS:
    n = len(next(iter(d.values())))
    empty = sum(int(np.sum(v == '')) if v.dtype.kind == 'U' else int(np.sum(np.isnan(v))) for v in d.values())
    keys = set(zip(*[v.tolist() for v in d.values()]))
    print(f'   {name}: {n} rows x {len(d)} columns; empty cells {empty}; duplicate rows {n - len(keys)}')

head('Columns the paper describes but neither sheet contains (3.1.1: socio-economic status, geographic distribution)')
for name, d, *_ in SETS:
    hits = [c for c in d if c.lower() == 'ses' or any(k in c.lower() for k in ('income', 'socio', 'urban', 'rural', 'geograph', 'region', 'location'))]
    print(f'   {name}: columns matching SES/income/geography: {hits if hits else "none"}')

head('Age range (3.1.1: "participants aged 6 to 18 years")')
for name, d, *_ in SETS:
    ages, counts = np.unique(d['Age'], return_counts=True)
    print(f'   {name}: ages {int(ages.min())}-{int(ages.max())}; rows per age {int(counts.min())}-{int(counts.max())}; age 18 rows: {int(np.sum(d["Age"] == 18))}')

head('Gender shares (3.1.1: "male (49.2%) and female (50.8%)")')
for name, d, *_ in SETS:
    n = len(d['Gender'])
    m = int(np.sum(d['Gender'] == 'Male'))
    f = int(np.sum(d['Gender'] == 'Female'))
    print(f'   {name}: male {m} ({100 * m / n:.1f}%), female {f} ({100 * f / n:.1f}%)')

head('Range of every numeric column (each fills a flat band with sharp edges)')
for name, d, *_ in SETS:
    print(f'   {name}:')
    for c, v in d.items():
        if v.dtype.kind == 'f':
            q = np.percentile(v, [25, 50, 75])
            print(f'     {c:26s} min {v.min():.6g}  Q1 {q[0]:.6g}  median {q[1]:.6g}  Q3 {q[2]:.6g}  max {v.max():.6g}')

head('IQR outliers (3.1.2-3.1.3: outliers identified with the IQR method)')
for name, d, *_ in SETS:
    tot = 0
    for c, v in d.items():
        if v.dtype.kind == 'f':
            q1, q3 = np.percentile(v, [25, 75])
            tot += int(np.sum((v < q1 - 1.5 * (q3 - q1)) | (v > q3 + 1.5 * (q3 - q1))))
    print(f'   {name}: values outside 1.5 x IQR in any numeric column: {tot}')

head('Mean fitness score by session frequency (Figure 9: more frequent sessions, higher predicted fitness)')
for name, d, fit, freq, inten, pe in SETS:
    s = ', '.join(f'{int(k)}: {d[fit][d[freq] == k].mean():.2f}' for k in np.unique(d[freq]))
    print(f'   {name} {fit} by {freq}: {s}')

head('Mean fitness score by activity intensity (Figure 10: moderate to high intensity, larger improvement)')
for name, d, fit, freq, inten, pe in SETS:
    s = ', '.join(f'{k}: {d[fit][d[inten] == k].mean():.2f}' for k in ['Low', 'Moderate', 'Vigorous'])
    print(f'   {name} {fit} by {inten}: {s}')

head('Mean fitness score by weekly PE time, in quartiles of PE time (Figure 11: rising, then a plateau)')
for name, d, fit, freq, inten, pe in SETS:
    edges = np.percentile(d[pe], [0, 25, 50, 75, 100])
    idx = np.clip(np.searchsorted(edges, d[pe], side='right') - 1, 0, 3)
    s = ', '.join(f'Q{k + 1}: {d[fit][idx == k].mean():.2f}' for k in range(4))
    print(f'   {name} {fit} by {pe} quartile: {s}')

head('Correlation of the fitness score with every other column, and a linear fit on all of them (paper Table 1: R2 0.85-0.92)')
for name, d, fit, *_ in SETS:
    y = d[fit]
    X = [np.ones_like(y)]
    rs = []
    for c, v in d.items():
        if c == fit:
            continue
        if v.dtype.kind == 'U':
            for lev in np.unique(v)[1:]:
                X.append((v == lev).astype(float))
        else:
            X.append(v)
            rs.append((c, np.corrcoef(v, y)[0, 1]))
    X = np.column_stack(X)
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    r2 = 1 - np.sum((y - X @ beta) ** 2) / np.sum((y - y.mean()) ** 2)
    big = max(rs, key=lambda t: abs(t[1]))
    print(f'   {name}: largest |r| with {fit}: {big[0]} r = {big[1]:+.3f}; linear fit on {X.shape[1] - 1} predictors R2 = {r2:.4f}')

head('How the two sheets relate')
n = len(E['Age'])
print(f'   Age in Augmented rows 2-{n + 1} equals Age in Extracted rows 2-{n + 1}: {int(np.sum(A["Age"][:n] == E["Age"]))} of {n} rows')
shared = [('Gender', 'Gender'), ('BMI', 'BMI'), ('Fitness_Score', 'FitnessScore'), ('Caloric_Expenditure', 'CaloricExpenditure')]
for ce, ca in shared:
    if E[ce].dtype.kind == 'U':
        same, how = int(np.sum(A[ca][:n] == E[ce])), ''
    else:
        same, how = int(np.sum(np.round(A[ca][:n], 1) == E[ce])), ' (Augmented rounded to 1 decimal)'
    print(f'   {ce} (Extracted) vs {ca} (Augmented), same sheet row{how}: {same} of {n} equal')
ekeys = set(zip(E['Age'].tolist(), E['Gender'].tolist(), E['BMI'].tolist(), E['Resting_Heart_Rate'].tolist(), E['Session_Frequency'].tolist()))
akeys = set(zip(A['Age'].tolist(), A['Gender'].tolist(), np.round(A['BMI'], 1).tolist(), np.round(A['RestingHeartRate']).tolist(), A['SessionFrequency'].tolist()))
print(f'   Extracted rows whose (Age, Gender, BMI to 1 decimal, resting heart rate to integer, session frequency) occur anywhere in Augmented: {len(ekeys & akeys)} of {n}')
print(f'   Columns only in Extracted: Activity_Distribution; ranges differ, e.g. BMI {E["BMI"].min():g}-{E["BMI"].max():g} vs {A["BMI"].min():.4g}-{A["BMI"].max():.4g}, '
      f'fitness {E["Fitness_Score"].min():g}-{E["Fitness_Score"].max():g} vs {A["FitnessScore"].min():.4g}-{A["FitnessScore"].max():.4g}')

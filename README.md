# Reproducing data in "Optimizing physical education schedules for long-term health benefits" with a random number generator

**Summary**

- Both datasets in the paper's supplementary file, `Extracted Dataset.xlsx` (2,700 rows, 11 columns) and `Augmented_Dataset.xlsx` (5,800 rows, 10 columns), are reproduced cell for cell: 87,700 of 87,700 cells.
- One short NumPy program reproduces each file: `np.random.seed(42)`, then one `randint`, `choice` or `uniform` call per column, in the sheet's column order.
- The paper presents the data as records "sourced from diverse and reliable repositories" of school-age children (section 3.1). Its augmentation section mentions synthetically generated activity metrics. The paper does not say that the extracted base dataset, or whole files, were generated.
- In both files the fitness score, which the paper's model predicts, is unrelated to every other column: a linear fit on all of them gives R² = 0.006 (Extracted) and 0.002 (Augmented). For its own model on fitness scores, the paper reports R² 0.92.

## Paper

Liang Tan, Qin Chen, Jianwei Wu, Mingbang Li, Tianyu Liu. "Optimizing physical education schedules for long-term health benefits". *Frontiers in Public Health* 13:1555977 (2025).
DOI: [10.3389/fpubh.2025.1555977](https://doi.org/10.3389/fpubh.2025.1555977) · Europe PMC: [PMC12206874](https://europepmc.org/article/PMC/PMC12206874)

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** The article's supplementary file is `Data_Sheet_1.ZIP`. You can download it from the article page at <https://www.frontiersin.org/articles/10.3389/fpubh.2025.1555977/full#supplementary-material> or from <https://pmc.ncbi.nlm.nih.gov/articles/PMC12206874/>. Inside it, the folder `Codes/` holds two workbooks:
   - `Extracted Dataset.xlsx`, sheet `Sheet1`, cells A1:K2701 (header row 1, data rows 2-2701);
   - `Augmented_Dataset.xlsx`, sheet `Sheet1`, cells A1:J5801 (header row 1, data rows 2-5801).

   `extracted_dataset.csv` and `augmented_dataset.csv` in this repository transcribe these sheets. Each has a `sheet_row` column and keeps every cell under the sheet's own column names, so you can check them against the originals.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Public-Health-2025-PMC12206874-10.3389--fpubh.2025.1555977-physical-education-data.git
   cd Frontiers-in-Public-Health-2025-PMC12206874-10.3389--fpubh.2025.1555977-physical-education-data
   ```
3. **Install.** You need Python 3. Then run:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy global generator (`np.random.seed`, i.e. `RandomState`). That stream has not changed between NumPy versions.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Extracted Dataset.xlsx: 2700 rows x 11 columns
     Age                        2700 of 2700
     Gender                     2700 of 2700
     BMI                        2700 of 2700
     Fitness_Score              2700 of 2700
     Resting_Heart_Rate         2700 of 2700
     Caloric_Expenditure        2700 of 2700
     Weekly_PE_Time             2700 of 2700
     Activity_Distribution      2700 of 2700
     Activity_Intensity         2700 of 2700
     Session_Frequency          2700 of 2700
     Facility_Utilization_Rate  2700 of 2700
     29700 of 29700 cells reproduced
   Augmented_Dataset.xlsx: 5800 rows x 10 columns
     Age                        5800 of 5800
     Gender                     5800 of 5800
     BMI                        5800 of 5800
     RestingHeartRate           5800 of 5800
     CaloricExpenditure         5800 of 5800
     FitnessScore               5800 of 5800
     WeeklyPEHours              5800 of 5800
     ActivityIntensityLevel     5800 of 5800
     SessionFrequency           5800 of 5800
     FacilityUtilizationRate    5800 of 5800
     largest difference between a stored decimal and its draw: 3 units in the last place
     58000 of 58000 cells reproduced

   87700 of 87700 published cells reproduced by np.random.seed(42).
   ```
   Success means the last line reads `87700 of 87700 published cells reproduced by np.random.seed(42).` and the exit status is 0. The script writes `compare.csv`, with the published value, the generated value and their difference for every cell.
5. **Check it by hand, without this repository's code.** Paste this into any Python session with NumPy:
   ```python
   import numpy as np
   np.random.seed(42)
   n = 2700
   age = np.random.randint(6, 18, n)
   gender = np.random.choice(['Male', 'Female'], n)
   bmi = np.round(np.random.uniform(15, 35, n), 1)
   for i in range(5):
       print(age[i], gender[i], bmi[i])
   ```
   It prints:
   ```
   12 Female 16.4
   9 Male 22.4
   16 Male 33.4
   13 Male 26.7
   10 Female 25.8
   ```
   These are `Extracted Dataset.xlsx`, `Sheet1`, cells A2:C6 (`Age`, `Gender`, `BMI` of the first five records): A2 = 12, B2 = Female, C2 = 16.4; A3 = 9, B3 = Male, C3 = 22.4; A4 = 16, B4 = Male, C4 = 33.4; A5 = 13, B5 = Male, C5 = 26.7; A6 = 10, B6 = Female, C6 = 25.8.

## Dataset

The supplementary ZIP holds the two workbooks and nothing else. The paper does not cite either file by name. Its data availability statement reads: "The original contributions presented in the study are included in the article/Supplementary material, further inquiries can be directed to the corresponding author."

What the paper says about its data (section 3.1, "Dataset collection and preprocessing"):

- "To create a robust framework for optimizing PE schedules, data were sourced from diverse and reliable repositories." The sources named are the Gym-Exercise-Data-Analysis Repository, the CDC's nutrition and physical activity data, and the New Jersey State Health Assessment Data, which "provided quarterly health metrics for school-aged children, such as BMI, cardiovascular health, and physical activity levels".
- 3.1.3: "Health-related features such as age, gender, BMI, fitness scores, resting heart rate, and caloric expenditure were collected to ensure a complete demographic and health profile. PE schedule-specific features like weekly PE time, activity distribution, activity intensity levels, session frequency, and facility utilization rates were included to evaluate and optimize PE sessions". These are the eleven columns of `Extracted Dataset.xlsx`, in the same order.
- 3.1.1: "the dataset includes participants aged 6 to 18 years" and "the dataset maintains a near-equal distribution of male (49.2%) and female (50.8%) participants".
- 3.1.4 "Data augmentation": "Synthetic data generation: time-series patterns of activity metrics were synthetically generated to simulate diverse PE scenarios"; "Temporal noise injection: variability in daily PA levels was introduced to reflect real-world fluctuations in student activity patterns"; "Scenario-based augmentation: simulated variations in PE schedules, activity intensities, and caloric expenditures were incorporated to enhance the dataset's comprehensiveness".
- 5.2: "comparative analyses were conducted between models trained solely on real-world data and those trained on a combination of real and synthetic data."

The model is trained to predict fitness scores. Table 1 reports R² "0.92 (0.91, 0.93)" for the proposed model and 0.85-0.90 for four comparison models.

## Finding

This program regenerates every cell of both workbooks:

```python
import numpy as np

# Codes/Extracted Dataset.xlsx (2700 rows)
np.random.seed(42)
n = 2700
extracted = {
    'Age': np.random.randint(6, 18, n),
    'Gender': np.random.choice(['Male', 'Female'], n),
    'BMI': np.round(np.random.uniform(15, 35, n), 1),
    'Fitness_Score': np.random.randint(50, 120, n),
    'Resting_Heart_Rate': np.random.randint(50, 100, n),
    'Caloric_Expenditure': np.round(np.random.uniform(100, 500, n), 1),
    'Weekly_PE_Time': np.round(np.random.uniform(1, 10, n), 1),
    'Activity_Distribution': np.random.choice(['Aerobic', 'Strength', 'Team Sports', 'Mixed'], n),
    'Activity_Intensity': np.random.choice(['Low', 'Moderate', 'Vigorous'], n),
    'Session_Frequency': np.random.randint(1, 6, n),
    'Facility_Utilization_Rate': np.round(np.random.uniform(0.5, 1.0, n), 2),
}

# Codes/Augmented_Dataset.xlsx (5800 rows), the same seed set again
np.random.seed(42)
n = 5800
augmented = {
    'Age': np.random.randint(6, 18, n),
    'Gender': np.random.choice(['Male', 'Female'], n),
    'BMI': np.random.uniform(15, 30, n),
    'RestingHeartRate': np.random.uniform(60, 100, n),
    'CaloricExpenditure': np.random.uniform(200, 800, n),
    'FitnessScore': np.random.uniform(0, 100, n),
    'WeeklyPEHours': np.random.uniform(3, 15, n),
    'ActivityIntensityLevel': np.random.choice(['Low', 'Moderate', 'Vigorous'], n),
    'SessionFrequency': np.random.randint(1, 6, n),
    'FacilityUtilizationRate': np.random.uniform(50, 100, n),
}
```

- **Distributions.** Every column is an independent uniform draw. Integers come from `randint(low, high)`, which excludes `high`, so ages run 6-17 and fitness scores 50-119. Labels come from `choice` with equal probabilities, and decimals from `uniform(low, high)`.
- **Rounding.** In `Extracted Dataset.xlsx` the decimal columns equal the draws rounded with `np.round` to the printed decimals: 1 for BMI, caloric expenditure and weekly PE time, 2 for facility utilisation. In `Augmented_Dataset.xlsx` they are the unrounded draws. Excel stored them as doubles that differ from the generated doubles by at most 3 units in the last place, so they agree to 15 significant digits, Excel's own precision.
- **Order.** Each file is one pass through the stream after `seed(42)`, column by column in the sheet's own order. The Augmented file restarts the seed, so its first 2,700 ages equal the Extracted file's ages. After that the two files diverge, because each column call draws 2,700 or 5,800 values.
- **No derived columns.** No column is computed from another.
- The paper does not say that these files, or the extracted base data, were generated with a random number generator.

See "How to reproduce" to run and check it.

## Published vs generated values

`Extracted Dataset.xlsx`, `Sheet1`, 6 of 11 columns. Generated values are rounded as printed.

<table>
<tr><th rowspan="2">sheet row</th><th colspan="2"><code>Age</code></th><th colspan="2"><code>Gender</code></th><th colspan="2"><code>BMI</code></th><th colspan="2"><code>Fitness_Score</code></th><th colspan="2"><code>Caloric_Expenditure</code></th><th colspan="2"><code>Weekly_PE_Time</code></th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>12</td><td>12</td><td>Female</td><td>Female</td><td>16.4</td><td>16.4</td><td>67</td><td>67</td><td>154.8</td><td>154.8</td><td>8.1</td><td>8.1</td></tr>
<tr><td>3</td><td>9</td><td>9</td><td>Male</td><td>Male</td><td>22.4</td><td>22.4</td><td>101</td><td>101</td><td>236.4</td><td>236.4</td><td>7.0</td><td>7.0</td></tr>
<tr><td>4</td><td>16</td><td>16</td><td>Male</td><td>Male</td><td>33.4</td><td>33.4</td><td>95</td><td>95</td><td>175.1</td><td>175.1</td><td>7.0</td><td>7.0</td></tr>
<tr><td>5</td><td>13</td><td>13</td><td>Male</td><td>Male</td><td>26.7</td><td>26.7</td><td>93</td><td>93</td><td>428.5</td><td>428.5</td><td>7.0</td><td>7.0</td></tr>
<tr><td>6</td><td>10</td><td>10</td><td>Female</td><td>Female</td><td>25.8</td><td>25.8</td><td>71</td><td>71</td><td>465.9</td><td>465.9</td><td>5.6</td><td>5.6</td></tr>
<tr><td colspan="13" align="center"><i>rows 7-2699: see <code>compare.csv</code></i></td></tr>
<tr><td>2700</td><td>17</td><td>17</td><td>Female</td><td>Female</td><td>23.2</td><td>23.2</td><td>53</td><td>53</td><td>420.8</td><td>420.8</td><td>6.2</td><td>6.2</td></tr>
<tr><td>2701</td><td>12</td><td>12</td><td>Female</td><td>Female</td><td>27.1</td><td>27.1</td><td>66</td><td>66</td><td>390.7</td><td>390.7</td><td>2.5</td><td>2.5</td></tr>
</table>

`Augmented_Dataset.xlsx`, `Sheet1`, 4 of 10 columns, shown to 15 significant digits.

<table>
<tr><th rowspan="2">sheet row</th><th colspan="2"><code>Age</code></th><th colspan="2"><code>BMI</code></th><th colspan="2"><code>FitnessScore</code></th><th colspan="2"><code>WeeklyPEHours</code></th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>12</td><td>12</td><td>17.6336966645192</td><td>17.6336966645192</td><td>23.0306443409656</td><td>23.0306443409656</td><td>9.05893698530169</td><td>9.05893698530169</td></tr>
<tr><td>3</td><td>9</td><td>9</td><td>17.6633687956983</td><td>17.6633687956983</td><td>49.3048646287057</td><td>49.3048646287057</td><td>7.25788056051992</td><td>7.25788056051992</td></tr>
<tr><td>4</td><td>16</td><td>16</td><td>28.7275070696183</td><td>28.7275070696183</td><td>80.0964764767818</td><td>80.0964764767818</td><td>11.3459889485438</td><td>11.3459889485438</td></tr>
<tr><td>5</td><td>13</td><td>13</td><td>21.9780814968251</td><td>21.9780814968251</td><td>35.3993850476266</td><td>35.3993850476266</td><td>5.20637294313861</td><td>5.20637294313861</td></tr>
<tr><td>6</td><td>10</td><td>10</td><td>15.9478241891177</td><td>15.9478241891177</td><td>56.4815781991971</td><td>56.4815781991971</td><td>9.12407711700967</td><td>9.12407711700967</td></tr>
<tr><td colspan="9" align="center"><i>rows 7-5799: see <code>compare.csv</code></i></td></tr>
<tr><td>5800</td><td>8</td><td>8</td><td>29.8757134318116</td><td>29.8757134318116</td><td>18.7131432708181</td><td>18.7131432708181</td><td>4.48864346809584</td><td>4.48864346809584</td></tr>
<tr><td>5801</td><td>6</td><td>6</td><td>19.5370174047727</td><td>19.5370174047727</td><td>46.3682269225918</td><td>46.3682269225918</td><td>8.64260213688076</td><td>8.64260213688076</td></tr>
</table>

`compare.csv` has every cell of both files (87,700 rows): `file`, `sheet_row`, `cell`, `column`, `published`, `generated` (the exact draw) and `diff`.

## Supporting observations

`python checks.py` (no generator involved):

1. Neither file has an empty cell or a duplicate row (2,700 × 11 and 5,800 × 10).
2. Neither file has a socio-economic status or geographic column. Section 3.1.1 reports shares for both (low/middle/high income 34.5/42.7/22.8%; urban/suburban/rural 55.1/30.6/14.3%).
3. Ages run 6-17 in both files; no row is 18. Section 3.1.1 says "aged 6 to 18 years".
4. Gender: Extracted has 1,366 male (50.6%) and 1,334 female (49.4%). Augmented has 2,875 male (49.6%) and 2,925 female (50.4%). Section 3.1.1 reports male 49.2% and female 50.8%.
5. Every numeric column fills a flat band with sharp edges. In Extracted, BMI runs 15.0-35.0 with quartiles 19.9 / 24.8 / 29.8, and caloric expenditure 100.4-499.9. No value in either file lies outside 1.5 × IQR, although sections 3.1.2-3.1.3 describe IQR outlier removal.
6. Figure 9 says students with more frequent PE sessions "exhibit higher predicted fitness improvements". Mean fitness score by session frequency 1-5 is 85.16, 85.37, 85.05, 84.33, 83.10 (Extracted) and 49.54, 52.25, 50.12, 51.56, 49.97 (Augmented).
7. Figure 10 says moderate to high intensity "contribute more significantly to fitness improvements". Mean fitness by intensity (Low / Moderate / Vigorous) is 84.33 / 84.12 / 85.29 (Extracted) and 49.87 / 51.09 / 51.09 (Augmented).
8. By quartile of weekly PE time, mean fitness is 83.96, 84.54, 85.67, 84.12 (Extracted) and 51.14, 50.84, 50.85, 49.89 (Augmented).
9. The largest correlation of the fitness score with any numeric column is r = −0.036 (Extracted, session frequency) and r = +0.025 (Augmented, age). A linear fit of the fitness score on all other columns, with labels one-hot encoded, gives R² = 0.0060 (Extracted, 13 predictors) and 0.0019 (Augmented, 10 predictors).
10. The Augmented file does not contain the Extracted records. The same sheet row has the same age in all 2,700 rows (the shared seed), but the same BMI in only 10 rows and the same caloric expenditure in none. Only 13 of the 2,700 Extracted rows match a row anywhere in the Augmented file on age, gender, BMI (to 1 decimal), resting heart rate (to an integer) and session frequency. The Augmented file also uses other ranges: BMI 15-30 instead of 15-35, fitness 0-100 instead of 50-119. It has no `Activity_Distribution` column.

## Not explained

- Nothing in either workbook is left unreproduced: all 87,700 cells reproduce.
- How these files relate to the analyses in the paper. The paper's figures and Table 1 report model results (MSE, MAE, R²), not values that can be recomputed from the sheets. The low correlations in observations 6-9 describe the shared files, not necessarily the data the model was trained on.
- Why `Augmented_Dataset.xlsx` has different column ranges and no rows in common with `Extracted Dataset.xlsx`, given that section 3.1.4 describes augmentation as adding synthetic patterns, noise and variations to the data.

## Open checks

- Whether the authors have other data from the three named repositories that would replace the shared files.
- No earlier version (preprint, thesis or conference paper) was looked for beyond the article itself.
- Whether the training code ("Codes" is the folder name inside the ZIP) was shared anywhere. The ZIP holds only the two workbooks.

## Technical notes

- `randint` with a range below 2³² and `choice` with a short list each use single 32-bit words of the Mersenne Twister, with rejection sampling. `uniform` uses two words per draw. So in the screen's terms, the Extracted `BMI` column is draws 3139-5838 of the seed-42 `random_sample` stream. `Caloric_Expenditure` and `Weekly_PE_Time` are draws 10054-12753 and 12754-15453 of the same stream shifted by one word. The screen found only these three columns. The one program above accounts for them and for the other eight columns.
- `extracted_dataset.csv` and `augmented_dataset.csv` write each stored cell value as its shortest round-trip decimal. For example, the stored `16.399999999999999` is written `16.4`, the same double.

## Status

- Found with `rngdetect` version 0.3.0 (PMC Open Access supplementary-spreadsheet screen, 2026-12-12).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Data_Sheet_1.ZIP/Codes/Extracted Dataset.xlsx | `np.random.seed(42)`, then `15 + 20 * np.random.random_sample(5839)` | `rng(42)`, then `15 + 20 * rand(5839, 1)` | 3139–5838 | 2700 of 2700 |
| F1B2 | Data_Sheet_1.ZIP/Codes/Extracted Dataset.xlsx | `np.random.seed(42)`, then `np.random.randint(0, 2**16)`, then `100 + 400 * np.random.random_sample(12754)` | — | 10054–12753 | 2700 of 2700 |
| F1B3 | Data_Sheet_1.ZIP/Codes/Extracted Dataset.xlsx | `np.random.seed(42)`, then `np.random.randint(0, 2**16)`, then `1 + 9 * np.random.random_sample(15454)` | — | 12754–15453 | 2700 of 2700 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this file |
| `extracted_dataset.csv` | transcription of `Codes/Extracted Dataset.xlsx`, `Sheet1` (2,700 rows) |
| `augmented_dataset.csv` | transcription of `Codes/Augmented_Dataset.xlsx`, `Sheet1` (5,800 rows) |
| `replay.py` | regenerates both files with NumPy and compares every cell; writes `compare.csv` |
| `compare.csv` | published, generated and difference for all 87,700 cells |
| `checks.py` | checks against the paper's text that need no generator |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "The author(s) declare that financial support was received for the research and/or publication of this article. This work was supported by the following projects: Science Popularization Project of Sichuan Provincial Department of Science and Technology (25KJPX0387): Sowing the Seeds of Health in Childhood: Popularization and Application of a Primary School Workout Routine Based on Traditional Chinese Medicine Daoyin Culture, Science Popularization Project of Sichuan Provincial Department of Science and Technology (24KJPX0068): Ethnic Clock, Health Code: Popularization, Application, and Promotion of Traditional Chinese Medicine Intangible Cultural Heritage Health Care Techniques Based on the 24 Solar Terms, Project of China Association of Higher Education (24BJ0404): Research on the Revitalization and General Education Course Construction of Zhubing Yuanhoulun·Daoyin Fa Based on the O-AMAS Model, and Educational Reform Project of Chengdu University of Traditional Chinese Medicine: Construction and Practical Research of a General Education Course on G."

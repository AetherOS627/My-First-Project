# Beginner Data Analysis Project: Exploring Antimicrobial Susceptibility

## Project overview
This beginner-friendly project uses a **simulated teaching dataset** to practise cleaning, summarising and visualising antimicrobial susceptibility testing (AST) data.

It explores:
- the number of isolates and organism groups represented;
- susceptibility interpretations (Susceptible, Intermediate and Resistant);
- resistance percentages by antibiotic;
- mean inhibition-zone diameter by antibiotic.

## Important data-integrity note
**Every record in `data/simulated_ast_data.csv` is fictional and was created for learning.**
The dataset is not from a hospital, laboratory, patient, or the author's undergraduate project. Do not cite these results as real research findings or use them to make clinical decisions. The zone diameters and interpretations are illustrative and are not intended to represent clinical breakpoints. In real AST work, interpretation must follow the current standard and organism–drug-specific criteria used by the laboratory (for example, the applicable CLSI or EUCAST standard).

## Dataset
File: `data/simulated_ast_data.csv`

Each row represents one isolate–antibiotic test result.

| Column | Meaning |
|---|---|
| `isolate_id` | Anonymous teaching identifier for an isolate |
| `organism` | Simulated bacterial identification |
| `specimen_type` | Simulated specimen category |
| `patient_sex` | Simulated demographic category |
| `patient_age` | Simulated age in years |
| `antibiotic` | Antibiotic tested |
| `zone_diameter_mm` | Illustrative inhibition-zone diameter in millimetres |
| `interpretation` | Simulated S/I/R category |

## How to run
1. Install Python 3.
2. Install dependencies: `pip install pandas matplotlib`
3. From the project folder, run: `python scripts/analyze_ast.py`

The script prints summary tables and saves two charts in the `outputs/` folder.

## Suggested research questions
1. Which antibiotic has the highest simulated resistance percentage?
2. What proportion of all simulated test results are classified as susceptible?
3. How do simulated interpretations differ across the three antibiotics?
4. What limitations should be acknowledged when using a small, simulated dataset?

## Learning outcomes
By completing this project, you will practise:
- reading a CSV file with pandas;
- checking data structure and missing values;
- grouping and summarising observations;
- calculating percentages;
- creating bar charts;
- writing cautious interpretations.

## Reproducibility and ethics
This is a training exercise only. Keep simulated data clearly labelled. Never upload identifiable patient information, confidential laboratory records, or data you do not have permission to share.

# Final Report

This folder contains the written sections and final submission of Group 5's research project: **Digital Information Literacy and Responsible Generative AI Use Among Information Science Students at Addis Ababa University**.

## Working Drafts vs. Final Submission

The Markdown (`.md`) files in this folder are the plain-text working sections of the report used for version control and collaboration. **`Final_Report.pdf`** is the formal, LaTeX-typeset submission—it compiles all sections into a single document and adds formal mathematical notation, figures, APA 7th references, and Appendices A and B.

All sample sizes, counts, percentages, and knowledge scores are consistent across the Markdown files, `Final_Report.pdf`, `analysis/results_tables.md`, and `analysis/analyze_responses.py`.

## Contents

| File | Description |
|---|---|
| `Final_Report.pdf` | Complete, submission-ready LaTeX-typeset report (includes title page, notation, figures, references, statements, and appendices) |
| `abstract.md` | Study abstract and keywords |
| `introduction.md` | Background, problem statement, research questions, and objectives |
| `methodology.md` | Research design, sampling, instrument, pilot study, data collection, analysis, and ethics |
| `results.md` | Descriptive findings and Tables 1–8 |
| `discussion.md` | Interpretation of major findings, comparison with earlier studies, practical implications, and limitations |
| `conclusion_and_recommendations.md` | Summary answers to RQ1 and RQ2, and five recommendations |
| `contribution_statement.md` | Individual and collective contributions of Group 5 members |
| `ai_usage_declaration.md` | Transparent record of how generative AI tools were used and verified |

## Reproducing the Numbers

Every statistic reported in these files can be reproduced from the cleaned dataset by running:

```bash
python analysis/analyze_responses.py data/cleaned_responses.csv

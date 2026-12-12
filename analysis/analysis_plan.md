# Data Analysis Plan

## Approach
Quantitative and descriptive. Responses are summarised with frequencies, percentages and a simple knowledge score. No inferential tests are used.

## Data preparation
1. Export the responses from the linked Google Sheet and keep the raw export unchanged (`data/raw_responses.csv`).
2. Remove the Timestamp column. No names, student IDs or email addresses are collected.
3. Exclude the test submission made by a research team member (response 1), and any respondent who did not consent or had never used generative AI.
4. Code the responses numerically as set out in `data/data_dictionary.md` and save the cleaned file as `data/cleaned_responses.csv`.

## Missing or incomplete responses
Respondents who left an item blank are left out of the percentages for that item only, and the n is reported for every table. A total knowledge score is calculated only for respondents who answered all five knowledge items. The number of respondents not scored is reported.

## Summarising the data
- **Single-choice items:** frequency and percentage of respondents who answered.
- **Multiple-response items (Q4, Q6, Q14):** number and percentage of respondents who selected each option. Percentages can add to more than 100%.
- **Likert items (Q8, Q15):** reported as disagree (1-2), neutral (3) and agree (4-5), with full distributions in the appendix.
- **Knowledge items (Q9-Q13):** percentage correct for each item, and the mean, standard deviation, median and distribution of the total score. Total scores are also grouped as Low (0-1), Medium (2-3) and High (4-5) for description. The key is in `analysis/answer_key_and_scoring.md`.
- **Reported practice and knowledge:** respondents who agreed that they check whether AI references exist, and those who agreed that they check facts against other sources, are compared descriptively with their answers to the matching knowledge items (Q9 and Q10).

## Mapping items to the research questions
| Items | Addresses |
|---|---|
| Q8 (verification practices) and Q9-Q13 (knowledge) | RQ1 / Objective 1: knowledge of evaluating AI-generated information, verifying references and citing |
| Q3-Q7 (tools, frequency, purposes, unedited submission) | RQ2 / Objective 2: how students report using generative AI |
| Q14-Q15 (challenges, rules, training, dependence) | Supporting context for RQ2 and the recommendations |
| Q1-Q2 | Respondent profile |

## Reporting
Tables are in `analysis/results_tables.md` and are used in `report/results.md`. Results describe the respondents only and are not generalised to all Information Science students, and no claims of cause and effect are made.

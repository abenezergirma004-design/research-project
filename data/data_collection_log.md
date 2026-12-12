# Data Collection Log

## Overview
- **Instrument:** Anonymous Google Forms questionnaire (consent question and 15 questions in 5 sections)
- **Target population:** Information Science students, Addis Ababa University
- **Sampling:** Convenience sampling
- **Distribution date:** 8 December 2026
- **Collection closed:** 11 December 2026

## Distribution
| Date | Channel | Notes |
|---|---|---|
| 2026-12-08 | The research group's own class section group | Link shared with the consent statement |
| 2026-12-08 | Additional AAU student groups | Same link and consent statement |

## Pilot
Before distribution the questionnaire was tested with two classmates. No changes were made. Details are in `pilot-study/pilot_report.md`.

## Responses
| Item | Count |
|---|---|
| Responses received | 27 |
| Test submission by a research team member (response 1), excluded | 1 |
| Declined consent | 0 |
| Never used generative AI for academic work | 0 |
| **Valid responses used in the analysis** | **26** |

## Data quality notes
- All 27 responses carry the timestamp date 9 December 2026.
- 24 of the 26 valid respondents answered all five knowledge items. The other 2 are not given a total score, but their answers are used in the item-level results.
- 4 respondents left the challenges question blank, and a few left individual Likert items blank. The n for each item is reported in the results.
- Research team members did not complete the questionnaire as respondents.

## Data handling
- The raw export is kept unchanged except that the Timestamp column was removed (`data/raw_responses.csv`, 27 rows).
- The cleaned dataset (`data/cleaned_responses.csv`, 26 rows) excludes the test submission and uses numeric codes (see `data/data_dictionary.md`).
- No names, student IDs or email addresses were collected.

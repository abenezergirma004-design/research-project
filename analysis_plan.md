# Data Analysis Plan

## 1. Analysis Approach

The study uses a quantitative, descriptive approach. Questionnaire responses will be summarized using frequencies and percentages to identify patterns in students' use of generative AI and their ability to evaluate AI-generated information.

**Tools:**
- Google Forms (initial response summaries)
- Google Sheets / Microsoft Excel (data preparation and analysis)

## 2. Data Preparation

1. Export questionnaire responses from Google Forms as a CSV file.
2. Preserve the original export unchanged in `data/raw/`.
3. Remove the Timestamp column from the cleaned analysis dataset.
4. Check for duplicate submissions and obvious invalid entries. Any exclusions must be documented and justified.
5. Check responses for completeness and consistency.
6. Save the cleaned dataset separately in `data/processed/`.
7. Exclude respondents who declined consent, where applicable.

Respondents who answered No to Q3 will not automatically be excluded. Their responses will be retained unless the approved research design establishes a specific eligibility restriction.

## 3. Missing or Incomplete Responses

All Q1–Q16 questions are required, while Q17 is optional and will not be analyzed statistically.

- Incomplete submissions will be identified and counted.
- Any exclusions due to incomplete responses will be documented.
- Q17 responses may be reviewed qualitatively to provide additional context, where relevant.

## 4. Summarizing the Data

**Single-choice questions:**

Calculate the frequency and percentage of respondents selecting each answer.

**Multiple-response questions (Q4, Q6, Q15):**

Calculate the number of respondents selecting each option. Percentages will use the total number of valid respondents as the denominator. Since respondents can select multiple options, percentages may exceed 100% when added together.

**Likert-scale items (Q9, Q16):**

Prepare frequency and percentage tables for each statement using the original five response categories:

- Strongly Disagree
- Disagree
- Neutral
- Agree
- Strongly Agree

For additional interpretation, Agree and Strongly Agree may be combined into an overall agreement category, while Disagree and Strongly Disagree may be combined into an overall disagreement category.

## 5. Digital Information Literacy Score (RQ1)

A literacy score will be calculated using questions Q10–Q14.

- One point will be awarded for each correct answer.
- Total possible score: 0–5.

**Literacy levels:**

| Score | Classification |
|---|---|
| 0–1 | Low |
| 2–3 | Medium |
| 4–5 | High |

The analysis will report:
- Number and percentage of respondents in each literacy level.
- Percentage of respondents answering each question correctly.
- Overall distribution of literacy scores.

The answer key and scoring procedure will be documented in `analysis/answer_key_and_scoring.md`.

## 6. Mapping Questionnaire Items to Research Questions and Objectives

| Questionnaire Items | Research Question / Objective |
|---|---|
| Q9, Q10–Q14 | RQ1 / Objective 1: Ability to evaluate AI-generated information |
| Q3–Q8 | RQ2 / Objective 2: How students use generative AI tools |
| Q15, Q16 | Objective 3: Challenges related to responsible AI use |
| Q1–Q2 | Respondent background |

## 7. Reporting Results

Results will be organized into tables and summarized in `analysis/results_tables.md`.

The findings will be interpreted in relation to the research questions and objectives and incorporated into the final research report.

Because convenience sampling is used, findings will be presented as descriptive results from the respondents rather than generalized to all Information Science students at Addis Ababa University.

## 8. Reproducibility

The repository will contain:
- Original anonymized response export.
- Cleaned dataset.
- Data dictionary.
- Answer key and scoring procedure.
- Analysis plan.
- Results tables and supporting analysis files.

These materials will document the steps followed in preparing and analyzing the research data.

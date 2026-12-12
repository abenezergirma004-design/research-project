

# Digital Information Literacy and Responsible Generative AI Use Among Information Science Students at Addis Ababa University

**Course:** Research and Technical Writing  
**University:** Addis Ababa University, School of Information Science, Department of Information Science  
**Instructor:** Dr. Ermias Abebe Kassa  
**Academic year:** 2026  
**Group:** 5

## Project overview

This project examines digital information literacy and responsible generative AI use among Information Science students at Addis Ababa University. It looks at what students know about evaluating AI-generated academic information, verifying references and citing responsibly, and at how they report using tools such as ChatGPT, Gemini and Claude when completing assignments.

### Research questions

1. What knowledge do Information Science students at Addis Ababa University demonstrate about evaluating AI-generated academic information, verifying references, and applying citation practices?
2. How do Information Science students at Addis Ababa University report using generative AI tools when completing academic assignments?

### Objectives

- **General objective:** To assess digital information literacy and responsible generative AI use among Information Science students at Addis Ababa University.
- **Specific objectives:**
  1. To assess students' knowledge of evaluating AI-generated academic information, verifying references, and applying citation practices.
  2. To examine how students report using generative AI tools when completing academic assignments.

## Method in brief

- **Design:** Quantitative, descriptive, cross-sectional survey.
- **Population and sampling:** Information Science students at AAU, recruited by convenience sampling through the group's class section and additional AAU student groups.
- **Instrument:** Anonymous Google Forms questionnaire (consent question and 15 questions in 5 sections), including five scored knowledge items.
- **Collection:** Distributed on 8 December 2026 and closed on 11 December 2026; 27 responses received, 1 test submission excluded, **26 valid responses**.
- **Analysis:** Descriptive statistics (frequencies, percentages, mean and distribution of the knowledge score).
- **Ethics:** Voluntary participation, consent question, no names, student IDs or emails collected.

## Repository structure

```text
/
├── README.md
├── proposal/
│   ├── README.md
│   ├── RTW_Group_5_proposal_original.pdf
│   └── RTW_Group_5_proposal_revised.pdf
├── instruments/
│   ├── questionnaire_final.pdf
│   └── questionnaire_documentation.md
├── pilot-study/
│   └── pilot_report.md
├── data/
│   ├── raw_responses.csv
│   ├── cleaned_responses.csv
│   ├── data_collection_log.md
│   └── data_dictionary.md
├── analysis/
│   ├── analysis_plan.md
│   ├── answer_key_and_scoring.md
│   ├── analyze_responses.py
│   └── results_tables.md
├── report/
│   ├── README.md
│   ├── abstract.md
│   ├── introduction.md
│   ├── methodology.md
│   ├── results.md
│   ├── discussion.md
│   ├── conclusion_and_recommendations.md
│   ├── contribution_statement.md
│   ├── ai_usage_declaration.md
│   └── Final_Report.pdf
├── presentation/
│   ├── presentation.ppt
│   └── presentation_slides.html
├── meeting-notes/
│   └── progress-log.md
└── references/
    └── references.md
```

### What each folder contains

| Folder | Contents |
|---|---|
| `proposal/` | The research proposal submitted on 28 October 2026 and the revised version (December 2026). |
| `instruments/` | The final questionnaire as shown to respondents, and its documentation (purpose, structure, development, pilot). |
| `pilot-study/` | Report on the pilot test with two classmates. |
| `data/` | Raw and cleaned datasets, the data collection log and the data dictionary. |
| `analysis/` | Analysis plan, scoring key, analysis script and results tables. |
| `report/` | Sections of the final report, the contribution statement, the AI usage declaration and the final PDF. |
| `presentation/` | PowerPoint slides and an HTML slide presentation explaining the research project. |
| `meeting-notes/` | Progress log and notes of group meetings. |
| `references/` | The reference list in APA 7th edition. |

## Datasets

- `data/raw_responses.csv`: All 27 responses exported from Google Forms, with the Timestamp column removed. Response 1 is a test submission by a group member.
- `data/cleaned_responses.csv`: The 26 valid responses, coded numerically as described in `data/data_dictionary.md`.

The datasets contain no names, student IDs, email addresses or timestamps.

## Software and tools

- **Google Forms:** Questionnaire and data collection.
- **Google Sheets / Microsoft Excel:** Organising and checking the responses.
- **Python 3 with pandas:** Descriptive analysis (`analysis/analyze_responses.py`).
- **GitHub:** Version control and project documentation.

Generative AI was used to support parts of this project. How it was used and how the output was checked is described in `report/ai_usage_declaration.md`.

## Reproducing the analysis

1. Download or clone this repository.
2. Install Python 3 and pandas:

   ```bash
   pip install pandas
   ```

3. From the repository root, run:

   ```bash
   python analysis/analyze_responses.py data/cleaned_responses.csv
   ```

4. The script prints the tables reported in `report/results.md` and `analysis/results_tables.md`: respondent profile, percentage correct on each knowledge item, the distribution, mean and standard deviation of the knowledge score, Likert items, AI use, challenges and training.

### How the cleaned dataset was made from the raw export

- Remove the Timestamp column.
- Exclude response 1 (test submission).
- Code the answers as set out in `data/data_dictionary.md`.
- Score the five knowledge items with the key in `analysis/answer_key_and_scoring.md` (1 point per correct answer, total out of 5 for respondents who answered all five items).

## Group members and roles

| Member | Role |
|---|---|
| Abiy Getahun | Coordinating the research, developing the proposal, research questions, objectives and methodology, overseeing documentation, and managing the GitHub repository. |
| Abenezer Girma | Identifying relevant academic sources, reviewing related studies, and contributing to the literature review. |
| Beakal Eliyas | Assisting in developing the questionnaire, reviewing questions, and preparing the pilot study. |
| Nathnael Esatu | Assisting with participant recruitment, questionnaire distribution, and organising the collected data. |
| Sofonias Asfaw | Assisting with data analysis, interpreting findings, preparing tables, and contributing to the final report. |

The actual contribution of each member is described in `report/contribution_statement.md`.


# Data Dictionary

This file describes the variables in `cleaned_responses.csv` (26 valid responses). The original question text is kept in `raw_responses.csv`.

## General rules
- One row per respondent. `response_id` is the position of the response in the original export (1 to 27). Response 1 was a test submission by a research team member and is excluded from the cleaned file, so the cleaned file runs from 2 to 27.
- A blank cell means the respondent did not answer that item.
- The Timestamp column was removed. No names, student IDs or email addresses were collected.
- Questionnaire numbers (Q1-Q15) refer to the final Google Form.

## Variables

| Variable | Question | Type | Coding |
|---|---|---|---|
| response_id | n/a | Identifier | Position in the raw export |
| consent | Consent question | Categorical | yes (all valid respondents) |
| year | Q1 Year of study | Ordinal | 2, 3 or 4 |
| gender | Q2 Gender | Categorical | Male, Female, Prefer not to say |
| used_ai | Q3 Ever used generative AI for academic work | Categorical | yes (all valid respondents) |
| tool_chatgpt, tool_claude, tool_copilot, tool_other | Q4 Tools used (multiple response) | Binary | 1 = selected, 0 = not selected |
| freq_use | Q5 Frequency of use for assignments | Ordinal | 1 = Rarely, 3 = Few times a week, 4 = Daily (code 2 is unused) |
| use_explain, use_summarize, use_write, use_code, use_refs, use_other | Q6 Purposes of use (multiple response) | Binary | 1 = selected, 0 = not selected |
| submit_unedited | Q7 Submits AI text with little or no editing | Ordinal | 1 = Never, 2 = Sometimes, 3 = Often, 4 = Always |
| lik_verify_facts | Q8a Checks AI facts against other sources | Likert | 1 = Strongly disagree ... 5 = Strongly agree |
| lik_check_refs | Q8b Checks whether AI references exist | Likert | 1-5 |
| lik_spot_errors | Q8c Can tell when an AI answer is inaccurate | Likert | 1-5 |
| lik_compare_sources | Q8d Compares more than one source | Likert | 1-5 |
| lik_aware_confident_errors | Q8e Knows AI can be wrong in a confident tone | Likert | 1-5 |
| k_citation | Q9 Verifying an AI citation | Binary (scored) | 1 = correct, 0 = incorrect |
| k_confident_answer | Q10 Confident but doubtful answer | Binary (scored) | 1 = correct, 0 = incorrect |
| k_true_statement | Q11 True statement about AI-generated text | Binary (scored) | 1 = correct, 0 = incorrect |
| k_reliable_source | Q12 Most reliable source | Binary (scored) | 1 = correct, 0 = incorrect |
| k_acknowledgment | Q13 Copying AI text without acknowledgment | Binary (scored) | 1 = correct, 0 = incorrect |
| lit_score | Sum of Q9-Q13 | Numeric | 0 to 5. Blank if any of the five items was not answered |
| lit_level | Grouping of lit_score | Ordinal | Low (0-1), Medium (2-3), High (4-5) |
| ch_accuracy, ch_fake_refs, ch_overdepend, ch_policy, ch_plagiarism, ch_access, ch_prompts | Q14 Challenges (multiple response) | Binary | 1 = selected, 0 = not selected |
| ch_blank | Q14 left blank | Binary | 1 = no challenge selected (item left blank), 0 = at least one selected |
| lik_policy_aware | Q15a Aware of AI-use rules | Likert | 1-5 |
| lik_training | Q15b Received training or guidance | Likert | 1-5 |
| lik_overdepend | Q15c Depends too much on AI | Likert | 1-5 |
| lik_need_training | Q15d Students need training on evaluating AI output | Likert | 1-5 |

## Notes
- Answer options that no respondent selected (for example other AI tools such as Gemini or DeepSeek, or purposes such as translation) have no column in the cleaned file.
- The correct answers used for scoring are in `analysis/answer_key_and_scoring.md`.

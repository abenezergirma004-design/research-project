# Data Dictionary

Coding is used in the analysis file. The original text responses are kept in the raw export.

| Variable | Question | Type | Values / coding |
|---|---|---|---|
| consent | Agree to participate | Categorical | Yes / No (No excluded) |
| year | Year of study | Ordinal | 1 to 5 |
| gender | Gender | Categorical | Male, Female, Prefer not to say |
| used_ai | Ever used generative AI for academic work | Categorical | Yes / No (No excluded) |
| tool_chatgpt, tool_gemini, tool_claude, tool_copilot, tool_deepseek, tool_other | Q4 tools used | Binary | 1 = selected, 0 = not selected |
| freq_use | Q5 frequency of use | Ordinal | 1 Rarely, 2 A few times a month, 3 A few times a week, 4 Daily |
| use_explain, use_summarize, use_write, use_code, use_refs, use_fulldraft, use_translate, use_other | Q6 purposes | Binary | 1 = selected, 0 = not |
| submit_unedited | Q7 | Ordinal | 1 Never, 2 Sometimes, 3 Often, 4 Always |
| disclose_ai | Q8 | Ordinal | 1 Never, 2 Sometimes, 3 Often, 4 Always |
| lik_verify_facts, lik_check_refs, lik_spot_errors, lik_compare_sources, lik_aware_confident_errors | Q9 a-e | Ordinal | 1 Strongly disagree ... 5 Strongly agree |
| q10 to q14 | Knowledge items | Binary | 1 = correct, 0 = incorrect |
| lit_score | Sum of q10-q14 | Numeric | 0 to 5 |
| lit_level | From lit_score | Ordinal | Low (0-1), Medium (2-3), High (4-5) |
| ch_accuracy, ch_fake_refs, ch_overdepend, ch_policy, ch_plagiarism, ch_access, ch_prompts, ch_none, ch_other | Q15 challenges | Binary | 1 = selected, 0 = not |
| lik_policy_aware, lik_training, lik_overdepend, lik_need_training | Q16 a-d | Ordinal | 1 to 5 as above |
| comment | Q17 | Text | Optional, not coded |

## Notes
- Timestamp is removed before the dataset is shared.
- No names, emails or other identifiers are collected.

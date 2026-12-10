# Data Dictionary

## Dataset

**File:** `data/processed/cleaned_responses.csv`  
**Source:** `Digital Information Literacy and Responsible Generative AI Use (Responses).xlsx`, sheet `Form Responses 1`.  
**Rows:** 27 submitted responses.  
**Columns:** Timestamp and consent field removed from the analysis copy; original export should be retained unchanged in a restricted/raw location.  
**Missing values:** Blank cells are preserved as missing; they are not converted to zero or an assumed response.

## Variables

| Variable (source question) | Description | Data type | Notes |
|---|---|---|
| Q1 | What is your year of study? | Categorical | Original response wording retained. |
| Q2 | What is your gender? | Categorical | Original response wording retained. |
| Q3 | Have you ever used a generative AI tool (e.g. ChatGPT, Gemini, Claude) for academic work? | Categorical | Original response wording retained. |
| Q4 | Which AI tools do you use? (select all that apply) | Multiple response | Original response wording retained. |
| Q5 | How often do you use AI tools for assignments?  | Categorical | Original response wording retained. |
| Q6 | What do you use AI for in your assignments? (select all that apply) | Multiple response | Original response wording retained. |
| Q7 | How often do you submit AI-generated text with little or no editing? | Categorical | Original response wording retained. |
| Q8 | Rate your agreement with each statement. [I check AI-generated facts against other sources] | Likert scale | Original response wording retained. |
| Likert item 1 | Rate your agreement with each statement. [I check whether references given by AI actually exist] | Likert scale | Original response wording retained. |
| Likert item 2 | Rate your agreement with each statement. [I can tell when an AI answer is inaccurate or made up] | Likert scale | Original response wording retained. |
| Likert item 3 | Rate your agreement with each statement. [I compare answers from more than one source before using them] | Likert scale | Original response wording retained. |
| Likert item 4 | Rate your agreement with each statement. [I know AI tools can give wrong answers with a confident tone] | Likert scale | Original response wording retained. |
| Likert item 5 | An AI tool gives you a citation with author, year and journal name. What should you do first? | Categorical | Original response wording retained. |
| Knowledge item 1 | An AI answer sounds very confident but you are unsure it is correct. What is the best action? | Categorical | Original response wording retained. |
| Knowledge item 2 | Which statement about AI-generated text is TRUE? | Categorical | Original response wording retained. |
| Knowledge item 3 | Which source is the most reliable for an academic assignment? | Categorical | Original response wording retained. |
| Knowledge item 4 | You copy a paragraph from an AI tool into your assignment without any acknowledgment. This is best described as | Categorical | Original response wording retained. |
| Knowledge item 5 | Which challenges do you face when using AI for academic work? (select all that apply) | Multiple response | Original response wording retained. |
| Challenges item | Rate your agreement with each statement [I am aware of the AI-use rules at my university or department] | Likert scale | Original response wording retained. |
| Responsible-use Likert item 1 | Rate your agreement with each statement [I have received training or guidance on responsible AI use] | Likert scale | Original response wording retained. |
| Responsible-use Likert item 2 | Rate your agreement with each statement [I feel I depend too much on AI for assignments] | Likert scale | Original response wording retained. |
| Responsible-use Likert item 3 | Rate your agreement with each statement [I think students need training on how to evaluate AI output] | Likert scale | Original response wording retained. |

## Coding and interpretation

- Multiple-response answers are stored as comma-separated option labels. Split on commas for option-level counts; do not count the whole combination as one category.
- Likert responses retain their original labels (Strongly disagree, Disagree, Neutral, Agree, Strongly agree).
- Knowledge items are scored using the answer key in `analysis/answer_key_and_scoring.md` after the key is verified.
- The cleaned file excludes timestamps and the consent response. It does not contain names or email addresses in the exported columns.
- Do not publish raw data if any unexpected identifying information appears in free-text responses. Review before committing publicly.

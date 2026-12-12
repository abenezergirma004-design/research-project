"""Descriptive analysis for the generative-AI literacy questionnaire.

Run from the repository root:
    python analysis/analyze_responses.py data/cleaned_responses.csv

Requires pandas. The input is the cleaned, coded dataset described in
data/data_dictionary.md (26 valid responses). The script recomputes the
knowledge score from the five scored items (k_* columns), so the totals can be
checked against analysis/results_tables.md and report/results.md.
"""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "data/cleaned_responses.csv"
df = pd.read_csv(path)
N = len(df)


def pct(k, n):
    return f"{100 * k / n:.1f}%" if n else "n/a"


def single(col, labels=None):
    counts = df[col].value_counts(dropna=True).sort_index()
    print(f"\n{col} (n = {df[col].notna().sum()})")
    for value, k in counts.items():
        label = labels.get(value, value) if labels else value
        print(f"  {label}: {k} ({pct(k, df[col].notna().sum())})")


def multi(cols, base=None):
    base = N if base is None else base
    for col in cols:
        k = int(df[col].sum())
        print(f"  {col}: {k} ({pct(k, base)})")


def likert(cols):
    for col in cols:
        s = df[col].dropna()
        n = len(s)
        print(f"  {col}: disagree {int((s <= 2).sum())} ({pct((s <= 2).sum(), n)}), "
              f"neutral {int((s == 3).sum())} ({pct((s == 3).sum(), n)}), "
              f"agree {int((s >= 4).sum())} ({pct((s >= 4).sum(), n)}), n = {n}")


print(f"Valid responses: {N}")

print("\n=== Respondent profile ===")
single("year")
single("gender")

print("\n=== RQ1: Knowledge items (percentage correct) ===")
knowledge_cols = ["k_citation", "k_confident_answer", "k_true_statement",
                  "k_reliable_source", "k_acknowledgment"]
for col in knowledge_cols:
    s = df[col].dropna()
    print(f"  {col}: {int(s.sum())}/{len(s)} ({pct(s.sum(), len(s))})")

complete = df[knowledge_cols].notna().all(axis=1)
scores = df.loc[complete, knowledge_cols].sum(axis=1)
print(f"\nRespondents who answered all five items: {int(complete.sum())} "
      f"(not scored: {N - int(complete.sum())})")
print("Score distribution:")
for s_ in range(6):
    k = int((scores == s_).sum())
    print(f"  {s_}: {k} ({pct(k, len(scores))})")
print(f"Mean = {scores.mean():.2f}, SD = {scores.std():.2f}, median = {scores.median():g}")
levels = pd.cut(scores, [-1, 1, 3, 5], labels=["Low (0-1)", "Medium (2-3)", "High (4-5)"])
for level, k in levels.value_counts().reindex(["Low (0-1)", "Medium (2-3)", "High (4-5)"]).items():
    print(f"  {level}: {k} ({pct(k, len(scores))})")

print("\n=== RQ1: Self-reported verification practices (Likert) ===")
likert(["lik_verify_facts", "lik_check_refs", "lik_spot_errors",
        "lik_compare_sources", "lik_aware_confident_errors"])

print("\n=== RQ1: Reported practice vs matching knowledge item ===")
for lik, k_col in [("lik_check_refs", "k_citation"), ("lik_verify_facts", "k_confident_answer")]:
    agree = df[df[lik] >= 4]
    other = df[(df[lik] < 4) & df[lik].notna()]
    print(f"  {lik} -> {k_col}: agree {int(agree[k_col].sum())}/{len(agree)} "
          f"({pct(agree[k_col].sum(), len(agree))}); "
          f"neutral/disagree {int(other[k_col].sum())}/{len(other)} "
          f"({pct(other[k_col].sum(), len(other))})")

print("\n=== RQ2: Use of generative AI ===")
print("Tools used:")
multi(["tool_chatgpt", "tool_claude", "tool_copilot", "tool_other"])
single("freq_use", {1: "Rarely", 3: "Few times a week", 4: "Daily"})
print("Purposes:")
multi(["use_explain", "use_summarize", "use_code", "use_refs", "use_write", "use_other"])
single("submit_unedited", {1: "Never", 2: "Sometimes", 3: "Often", 4: "Always"})

print("\n=== Challenges, rules and training ===")
answered_ch = int((df["ch_blank"] == 0).sum())
print(f"Challenges (percentages of the {answered_ch} who answered):")
multi(["ch_accuracy", "ch_plagiarism", "ch_overdepend", "ch_fake_refs",
       "ch_policy", "ch_access", "ch_prompts"], base=answered_ch)
likert(["lik_policy_aware", "lik_training", "lik_overdepend", "lik_need_training"])

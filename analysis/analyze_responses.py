"""Descriptive analysis for the generative-AI literacy questionnaire.
Run from repository root:
    python analysis/analyze_responses.py data/processed/cleaned_responses.csv
Requires pandas.
"""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "data/processed/cleaned_responses.csv"
df = pd.read_csv(path)

# The first five knowledge columns follow the eight background/use columns.
knowledge_cols = list(df.columns[12:17])
answer_key = [
    "Search for the article to confirm it exists",
    "Check it against a textbook or a peer-reviewed source",
    "It can contain invented facts or references",
    "A peer-reviewed journal article",
    "Academic misconduct or lack of transparency",
]

print(f"Responses: {len(df)}")
print("\\nSingle-response frequency tables:")
for col in [df.columns[0], df.columns[1], df.columns[2], df.columns[5], df.columns[7]]:
    print(f"\\n{col}")
    print(df[col].value_counts(dropna=False))

print("\\nKnowledge item correctness:")
for col, correct in zip(knowledge_cols, answer_key):
    answered = df[col].notna().sum()
    n_correct = df[col].eq(correct).sum()
    pct = 100 * n_correct / answered if answered else 0
    print(f"{col}: {n_correct}/{answered} ({pct:.1f}%)")

complete = df[knowledge_cols].notna().all(axis=1)
scores = df.loc[complete, knowledge_cols].eq(answer_key).sum(axis=1)
print(f"\\nComplete knowledge cases: {complete.sum()}")
print("Score distribution:")
print(scores.value_counts().sort_index())

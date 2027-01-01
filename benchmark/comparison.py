import pandas as pd
import json
from sklearn.metrics import classification_report

df_truth = pd.read_csv("benchmark/ground_truth_100.csv")
df_llm = pd.read_csv("benchmark/llm_results.csv")
df_hybrid = pd.read_csv("benchmark/hybrid_results.csv")

# Convert JSON into separate columns
prediction1 = pd.json_normalize(
    df_llm["text"].apply(json.loads)
)

# Preserve email IDs
if "email_id" in df_llm.columns:
    prediction1["email_id"] = df_llm["email_id"]
else:
    # Only valid if original row order is verified
    prediction1["email_id"] = df_truth["email_id"].iloc[
        :len(prediction1)
    ].values

# Set indexes
actual = df_truth.set_index("email_id", verify_integrity=True)
llm = prediction1.set_index("email_id", verify_integrity=True)
hybrid = df_hybrid.set_index("email_id", verify_integrity=True)

# Find common email IDs
common_ids = actual.index.intersection(
    llm.index
).intersection(hybrid.index)

# Align all three datasets
actual = actual.loc[common_ids]
llm = llm.loc[common_ids]
hybrid = hybrid.loc[common_ids]

print("Total matched emails:", len(actual))

# Select actual non-spam emails
mask = actual["spam"].str.lower() == "ham"

y_test = actual.loc[mask, "priority"]

y_pred1 = llm.loc[mask, "priority"].fillna("Missing")
y_pred2 = hybrid.loc[mask, "priority"].fillna("Missing")

labels = ["High", "Medium", "Low"]

print("LLM Classification Report")
print(classification_report(
    y_test, y_pred1, labels=labels, zero_division=0
))

print("Hybrid Classification Report")
print(classification_report(
    y_test, y_pred2, labels=labels, zero_division=0
))
import pandas as pd
import json
from sklearn.metrics import classification_report

df_truth = pd.read_csv(r"benchmark/ground_truth_100.csv")
df_llm = pd.read_csv(r"benchmark/llm_results.csv")
df_hybrid = pd.read_csv(r"benchmark/hybrid_results.csv")

# Convert JSON into separate columns
prediction1 = pd.json_normalize(
    df_llm["text"].apply(json.loads)
)

# Add email IDs from ground truth
prediction1.insert(
    0, "email_id",
    df_truth["email_id"].iloc[:len(prediction1)].values
)

df_truth.dropna(inplace=True)
prediction1.dropna(inplace=True)
df_hybrid.dropna(inplace=True)

# Set indexes
actual = df_truth.set_index("email_id", verify_integrity=True)
llm = prediction1.set_index("email_id", verify_integrity=True)

# Select only emails processed by LLM
actual = actual.loc[llm.index]

print(actual.head())
print(llm.head())
print(df_hybrid.head())

print(actual["priority"].value_counts(dropna=False))
print(llm["priority"].value_counts(dropna=False))
print(df_hybrid["priority"].value_counts(dropna=False))

y_test = actual["priority"]
y_pred1 = llm["priority"]
y_pred2 = df_hybrid["priority"]

print(classification_report(y_test, y_pred2))

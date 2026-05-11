import pandas as pd

df = pd.read_csv('NEV_fault_dataset_cleaned.csv')

for i in df.columns:
    if df[i].dtype == object:
        out = df[i][df[i].str.contains('\?', na=False, regex=True)]
        if not out.empty:
            print(f"Col {i}:\n", out)

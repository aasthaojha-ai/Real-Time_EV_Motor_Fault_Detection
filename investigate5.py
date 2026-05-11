import pandas as pd

df = pd.read_csv('NEV_fault_dataset_cleaned.csv')

# check for any empty or whitespace strings
print("Whitespace:", (df.applymap(lambda x: isinstance(x, str) and x.strip() == '')).sum().sum())

# check if any row has value like 'missing', 'NA', 'N/A'
for i in df.columns:
    if df[i].dtype == object:
        out = df[i][df[i].str.contains('missing|NA|N/A', na=False, regex=True, case=False)]
        if not out.empty:
            print(f"Col {i}:\n", out)

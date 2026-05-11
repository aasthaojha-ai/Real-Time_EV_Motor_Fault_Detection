import pandas as pd

df = pd.read_csv('NEV_fault_dataset_cleaned.csv')

def length_without_dots(x):
    if isinstance(x, str):
        return len(x.replace('.', '').replace(',', ''))
    return 0

for col in df.columns:
    if col != 'Fault Label':
        print(f"Lengths for {col}:")
        lengths = df[col].apply(length_without_dots).value_counts()
        print(lengths)


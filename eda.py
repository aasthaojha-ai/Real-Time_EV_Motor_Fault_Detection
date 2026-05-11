import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

df = pd.read_csv('NEV_fault_dataset_cleaned.csv')

# Ensure artifacts directory exists
artifacts_dir = "artifacts"
os.makedirs(artifacts_dir, exist_ok=True)

# 1. Check correlations
correlations = df.corr()
print("Correlation Matrix:")
print(correlations.to_string())

# Find temperature column dynamically to avoid degree symbol char encoding issues
temp_col = [col for col in df.columns if 'Temp' in col and 'Ambient' not in col][0]

# 2. Plot graphs
# Vibration vs Fault
plt.figure(figsize=(8, 5))
sns.boxplot(x='Fault Label', y='Vibration (g)', data=df)
plt.title('Vibration vs Fault Label')
plt.savefig(os.path.join(artifacts_dir, 'vibration_vs_fault.png'))
plt.close()

# Temperature vs Fault
plt.figure(figsize=(8, 5))
sns.boxplot(x='Fault Label', y=temp_col, data=df)
plt.title('Temperature vs Fault Label')
plt.savefig(os.path.join(artifacts_dir, 'temperature_vs_fault.png'))
plt.close()

# Current vs Fault
plt.figure(figsize=(8, 5))
sns.boxplot(x='Fault Label', y='Current (A)', data=df)
plt.title('Current vs Fault Label')
plt.savefig(os.path.join(artifacts_dir, 'current_vs_fault.png'))
plt.close()

print("\nPlots successfully generated and saved.")

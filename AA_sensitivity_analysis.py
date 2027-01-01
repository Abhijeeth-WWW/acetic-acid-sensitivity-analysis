import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Load data
file_path = file_path= "data/AA sens data 1.2 cleaned.csv"
df = pd.read_csv(file_path)

# Define columns
indep = df.columns[0:5]   # A–E (inputs)
dep = df.columns[5:10]    # F–J (outputs)

# 2. CALCULATE SENSITIVITY (PEARSON CORRELATION)
pearson_corr = df[list(indep) + list(dep)].corr(method='pearson')

# Extract only input vs output relationships
sens_matrix = pearson_corr.loc[indep, dep]

# 3. VISUALIZE
plt.figure(figsize=(10, 6))
sns.heatmap(sens_matrix, annot=True, cmap='RdBu_r', center=0, fmt=".3f")
plt.title("Sensitivity Analysis (Pearson): Linear Effect of Inputs on Outputs")
plt.ylabel("Independent Variables (Inputs)")
plt.xlabel("Dependent Variables (Outputs)")
plt.tight_layout()
plt.show()


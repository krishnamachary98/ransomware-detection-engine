import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Ransomware_headers.csv")

# Select a subset of PE features for clarity (e.g., first 20 bytes)
pe_features = df.iloc[:, 4:24]  # columns 0–1023 start at index 4
pe_features['GR'] = df['GR']

# Compute correlation
corr = pe_features.corr()

# Plot heatmap
plt.figure(figsize=(10,8))
sns.heatmap(corr, cmap='coolwarm', center=0)
plt.title('Correlation Heatmap of First 20 PE Header Features')
plt.show()

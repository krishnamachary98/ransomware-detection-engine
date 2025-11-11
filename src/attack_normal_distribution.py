import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Ransomware_headers.csv")  # replace with your file path

# Count samples per class
class_counts = df['GR'].value_counts()  # 0 = goodware, 1 = ransomware

# Plot bar chart
plt.figure(figsize=(6,4))
class_counts.plot(kind='bar', color=['green', 'red'])
plt.title('Class Distribution (Goodware vs Ransomware)')
plt.xlabel('Class')
plt.ylabel('Number of Samples')
plt.xticks(ticks=[0,1], labels=['Goodware (0)','Ransomware (1)'], rotation=0)
plt.show()

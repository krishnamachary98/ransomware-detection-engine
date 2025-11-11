# run_model.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import matplotlib.pyplot as plt
import seaborn as sns

# Import preprocessing function from your module
from pre_process import preprocess_data

# ---------------------------
# Step 1: Preprocess Dataset
# ---------------------------
file_path = "Ransomware_headers.csv"
df = preprocess_data(file_path)

# ---------------------------
# Step 2: Features and Target
# ---------------------------
X = df.drop('GR', axis=1)
y = df['GR']

# ---------------------------w
# Step 3: Train/Test Split
# ---------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# ---------------------------
# Step 4: Train Random Forest Model
# ---------------------------
rf_model = RandomForestClassifier(n_estimators=100, random_state=42, class_weight='balanced')
rf_model.fit(X_train, y_train)

# ---------------------------
# Step 5: Predictions & Evaluation
# ---------------------------
y_pred = rf_model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred, target_names=["Benign", "Ransomware"]))

# Confusion Matrix
# Confusion Matrix
cm = confusion_matrix(y_test, y_pred)
plt.figure(figsize=(5,4))
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues",
            xticklabels=["Benign", "Ransomware"],
            yticklabels=["Benign", "Ransomware"])
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Confusion Matrix - Random Forest")

# Instead of plt.show() → save and close
plt.savefig("confusion_matrix.png")
plt.close()


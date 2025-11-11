# save_model.py
import joblib
from processed_rfdetect import rf_model, X  # import trained model and feature columns from run_model.py

# Save trained Random Forest model
joblib.dump(rf_model, "processed_rfdetect.pkl")
print("✅ Model saved as processed_rfdetect.pkl")

# Save feature columns for real-time alignment
joblib.dump(X.columns, "feature_columns.pkl")
print("✅ Feature columns saved as feature_columns.pkl")

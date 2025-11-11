# real_time_monitor.py
import os
import joblib
import numpy as np
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import warnings
# Load trained model
model = joblib.load("processed_rfdetect.pkl")

# Load feature columns from training
feature_columns = joblib.load("feature_columns.pkl")
num_features = len(feature_columns)

# Function to extract first 1024 bytes of PE file
def extract_pe_bytes(file_path):
    with open(file_path, "rb") as f:
        byte_data = f.read(1024)
        if len(byte_data) < 1024:
            byte_data += bytes(1024 - len(byte_data))
    return list(byte_data)

# Convert bytes into features matching training columns
def extract_pe_features(file_path):
    bytes_ = extract_pe_bytes(file_path)
    # Trim or pad bytes to match training features
    if len(bytes_) > num_features:
        bytes_ = bytes_[:num_features]
    elif len(bytes_) < num_features:
        bytes_ += [0] * (num_features - len(bytes_))
    return np.array(bytes_).reshape(1, -1)  # model expects 2D array
warnings.filterwarnings("ignore", message="X does not have valid feature names")

# Predict function
def predict_file(file_path):
    features = extract_pe_features(file_path)
    pred = model.predict(features)
    if pred[0] == 1:
        print(f"⚠️ Ransomware detected: {file_path}")
    else:
        print(f"File is safe: {file_path}")

# Watchdog event handler
class MonitorFolder(FileSystemEventHandler):
    def on_created(self, event):
        if event.src_path.endswith(".exe"):
            print(f"New file detected: {event.src_path}")
            try:
                predict_file(event.src_path)
            except Exception as e:
                print(f"Error processing {event.src_path}: {e}")

# Monitor folder
path_to_watch = "monitor_folder"
os.makedirs(path_to_watch, exist_ok=True)

observer = Observer()
observer.schedule(MonitorFolder(), path=path_to_watch, recursive=False)
observer.start()

print(f"Monitoring folder: {path_to_watch}")
try:
    while True:
        pass  # keep script running
except KeyboardInterrupt:
    observer.stop()
observer.join()

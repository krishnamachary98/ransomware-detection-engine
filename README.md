# Ransomware Detection using Machine Learning

This project focuses on detecting ransomware attacks using machine learning techniques, with a particular emphasis on analyzing attack patterns and normal distributions of system behavior.

## Project Structure

```
rfdetectiongpt/
├── data/                    # Data files
│   ├── raw/                 # Raw data files (CSVs, etc.)
│   └── processed/           # Processed data files (pickles, etc.)
├── docs/                    # Documentation
│   └── images/              # Images for documentation
├── models/                  # Trained models
├── src/                     # Source code
│   ├── attack_normal_distribution.py  # Main analysis script
│   ├── pre_process.py       # Data preprocessing
│   ├── processed_rfdetect.py # Ransomware detection processing
│   ├── real_time_monitor.py # Real-time monitoring
│   ├── heatmap.py           # Visualization utilities
│   └── save_model.py        # Model saving/loading
├── tests/                   # Test files
├── .gitignore              # Git ignore file
└── README.md               # This file
```

## Getting Started

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd rfdetectiongpt
   ```

2. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv venv
   .\venv\Scripts\activate  # On Windows
   source venv/bin/activate  # On macOS/Linux
   ```

3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   
   If you don't have a requirements.txt yet, install the necessary packages:
   ```bash
   pip install pandas numpy scikit-learn matplotlib seaborn
   ```

## Usage

### Running the Analysis
```bash
python src/attack_normal_distribution.py
```

### Real-time Monitoring
```bash
python src/real_time_monitor.py
```

## Features

- Analysis of ransomware attack patterns and their distributions
- Real-time monitoring of system behavior
- Visualization of attack patterns and detection results
- Model training and evaluation

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

Distributed under the MIT License. See `LICENSE` for more information.

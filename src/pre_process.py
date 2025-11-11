# pre_process.py
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.feature_selection import VarianceThreshold

def preprocess_data(file_path):
    """
    Loads and preprocesses the dataset:
    - Handles missing values
    - Removes duplicates
    - Removes irrelevant columns (ID, filename, family)
    - Feature selection (low variance)
    - Scaling
    Returns preprocessed DataFrame with features + target (GR)
    """
    # Load dataset
    df = pd.read_csv(file_path)
    
    # Handle missing values
    df.fillna(0, inplace=True)
    df.dropna(subset=['GR'], inplace=True)
    
    # Remove duplicates
    if 'ID' in df.columns:
        df.drop_duplicates(subset='ID', inplace=True)
    
    # Remove irrelevant columns
    irrelevant_cols = ['ID', 'filename', 'family']
    df = df.drop(columns=[col for col in irrelevant_cols if col in df.columns])
    
    # Select PE header features (all remaining numeric columns except GR)
    pe_features = df.drop('GR', axis=1)
    
    # Remove low-variance features
    selector = VarianceThreshold(threshold=0.01)
    X_selected = selector.fit_transform(pe_features)
    
    # Scale features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X_selected)
    
    # Create cleaned DataFrame
    df_cleaned = pd.DataFrame(X_scaled, columns=[f'Byte_{i}' for i in range(X_scaled.shape[1])])
    df_cleaned['GR'] = df['GR'].values
    
    return df_cleaned

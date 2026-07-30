import pandas as pd

def load_data(file_path):
    # Load Dataset
    df = pd.read_csv(file_path)
    return df


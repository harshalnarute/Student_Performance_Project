import pandas as pd

def load_data(filepath):
    # Load Dataset
    df = pd.read_csv(filepath)
    return df


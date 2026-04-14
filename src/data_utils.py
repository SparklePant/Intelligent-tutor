import pandas as pd
from sklearn.model_selection import train_test_split

def load_dataset(path="data/dataset.csv"):
    df = pd.read_csv(path)
    return df

def split_dataset(df):
    return train_test_split(df["text"], df["label"], test_size=0.2, random_state=42)
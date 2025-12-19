import pandas as pd
from pathlib import Path

DATA_RAW_PATH = Path("data/raw")
    
def load_csv(file_path: str) -> pd.DataFrame:
    file_path = DATA_RAW_PATH / file_path

    return pd.read_csv(file_path)

def load_parquet(file_path: str) -> pd.DataFrame:
    
    return pd.read_parquet(file_path)
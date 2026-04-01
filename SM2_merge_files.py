import polars as pl
import os

path = './'

data = [pl.read_parquet(os.path.join(path, f"data_{i}.parquet" for i in range(4)))]

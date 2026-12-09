import pandas as pd

data = pd.read_csv("Hdset.csv")

print(data.head(10));

data.info()

print(data.isnull().sum())
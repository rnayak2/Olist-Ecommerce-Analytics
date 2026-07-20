import pandas as pd
import os

path = r"C:\Users\Rishi\Desktop\Olist_Ecommerce-Analytics\Data"

for file in os.listdir(path):
    if file.endswith(".csv"):
        df = pd.read_csv(os.path.join(path, file))

        print("\n====================")
        print(file)
        print(df.shape)
        print(df.columns.tolist())
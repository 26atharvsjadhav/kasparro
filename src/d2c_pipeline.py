import pandas as pd

def load_d2c_data(path="data/Kasparro_Phase5_D2C_Synthetic_Dataset.xlsx"):
    df = pd.read_excel(path, sheet_name=None)  # multiple sheets
    print(f"✅ Loaded D2C dataset with sheets: {list(df.keys())}")
    return df

if __name__ == "__main__":
    load_d2c_data()

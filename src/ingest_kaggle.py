# src/ingest_kaggle.py

import pandas as pd
import os

def load_kaggle_data(apps_path, reviews_path):
    apps = pd.read_csv(apps_path)
    reviews = pd.read_csv(reviews_path)

    # Clean Price column
    if 'Price' in apps.columns:
        apps['Price'] = apps['Price'].replace({'\$': ''}, regex=True)
        apps['Price'] = pd.to_numeric(apps['Price'], errors='coerce')
        apps['Price'].fillna(0, inplace=True)

    # Clean Installs column
    if 'Installs' in apps.columns:
        apps['Installs'] = apps['Installs'].str.replace('[+,]', '', regex=True)
        apps['Installs'] = pd.to_numeric(apps['Installs'], errors='coerce').fillna(0).astype(int)

    # Optional: remove duplicates
    apps.drop_duplicates(subset=['App'], inplace=True)

    return apps, reviews


# Example test if run standalone
if __name__ == "__main__":
    apps, reviews = load_kaggle_data(
        "data/googleplaystore.csv",
        "data/googleplaystore_user_reviews.csv"
    )

import pandas as pd

def clean_and_merge(apps_path, reviews_path, output_path=None):
    apps = pd.read_csv(apps_path)
    reviews = pd.read_csv(reviews_path)
    
    # --- Clean Price ---
    if 'Price' in apps.columns:
        apps['Price'] = apps['Price'].replace({'\$': ''}, regex=True)
        apps['Price'] = pd.to_numeric(apps['Price'], errors='coerce').fillna(0)
    
    # --- Clean Installs ---
    if 'Installs' in apps.columns:
        apps['Installs'] = apps['Installs'].astype(str).str.replace('[+,]', '', regex=True)
        apps['Installs'] = pd.to_numeric(apps['Installs'], errors='coerce').fillna(0).astype(int)
    
    apps.drop_duplicates(subset=['App'], inplace=True)
    
    # --- Detect review column ---
    review_col_candidates = ['Review', 'Translated_Review', 'Content']
    review_col = next((col for col in review_col_candidates if col in reviews.columns), None)
    if review_col is None:
        raise ValueError(f"Could not find review column in {reviews_path}. Checked {review_col_candidates}")
    
    reviews = reviews[['App', review_col]]
    
    # --- Merge ---
    merged = pd.merge(apps, reviews, on='App', how='left')
    
    # Drop duplicates safely
    merged.drop_duplicates(subset=['App', review_col], inplace=True, ignore_index=True)
    
    if output_path:
        merged.to_csv(output_path, index=False)
        print(f"✅ Merged dataset saved at {output_path}")
    
    return merged


# Test if run standalone
if __name__ == "__main__":
    merged = clean_and_merge(
        "outputs/clean_apps.csv",
        "outputs/clean_reviews.csv"
    )

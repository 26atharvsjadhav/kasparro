import click
from ingest_kaggle import load_kaggle_data
from merge_datasets import clean_and_merge         # <-- import the function
from generate_insights import generate_insights    
#from unify_schema import normalize_appstore_data
from d2c_pipeline import load_d2c_data
from d2c_insights import calculate_funnel_metrics
import pandas as pd
from creative_generator import generate_creatives_gemini
from rapidapi_client import fetch_app_details


@click.group()
def cli():
    pass

# --- Mobile App Intelligence ---
@cli.command()
def ingest():
    from ingest_kaggle import load_kaggle_data
    apps, reviews = load_kaggle_data(
        "data/googleplaystore.csv",
        "data/googleplaystore_user_reviews.csv"
    )
    # Optional: save cleaned CSVs
    apps.to_csv("outputs/clean_apps.csv", index=False)
    reviews.to_csv("outputs/clean_reviews.csv", index=False)
    print("✅ CSVs cleaned and saved to outputs/")

@cli.command()
def merge():
    from merge_datasets import clean_and_merge
    merged = clean_and_merge(
        "outputs/clean_apps.csv",
        "outputs/clean_reviews.csv",
        "outputs/combined_apps.csv"
    )
    print("✅ Combined apps dataset ready at outputs/combined_apps.csv")


@cli.command()
@click.argument("app_name")
def appstore(app_name):
    """Fetch App Store data by app name"""
    fetch_app_details(app_name)

@cli.command()
def insights():
    """Generate AI insights from merged dataset"""
    generate_insights()

# --- D2C Extension ---
@cli.command(name="d2c_load")
def d2c_load_command():
    load_d2c_data()

@cli.command(name="d2c_insights")
def d2c_insights():
    """
    Calculate D2C funnel metrics (CAC, ROAS, Retention) from Sheet1
    """
    try:
        # Load the single sheet
        df = pd.read_excel(
            "data/Kasparro_Phase5_D2C_Synthetic_Dataset.xlsx", 
            sheet_name="Sheet1"
        )

        # Use the same df for both campaign & funnel
        calculate_funnel_metrics(df, df)

        print("✅ D2C insights calculated successfully from Sheet1")

    except FileNotFoundError:
        print("❌ Excel file not found at 'data/Kasparro_Phase5_D2C_Synthetic_Dataset.xlsx'")
    except Exception as e:
        print(f"❌ Error calculating D2C insights: {e}")

# D2C creatives command
@cli.command(name="d2c_creatives")
def d2c_creatives():
    """
    Generate D2C ad creatives, meta description, and PDP text
    using Gemini API and saved insights.
    """
    print("🔹 Generating D2C creatives using Gemini...")
    generate_creatives_gemini()
    print("✅ D2C creatives generated successfully!")

if __name__ == "__main__":
    cli()

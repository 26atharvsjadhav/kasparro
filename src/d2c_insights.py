import pandas as pd
import json

def calculate_funnel_metrics(df_campaign, df_funnel, out_path="outputs/d2c_insights.json"):
    # Standardize column names
    df_campaign.rename(columns={
        'spend_usd': 'Spend',
        'signups': 'Conversions',
        'revenue_usd': 'Revenue',
        'impressions': 'Impressions',
        'clicks': 'Clicks',
        'installs': 'Installs',
        'first_purchase': 'First_Purchase',
        'repeat_purchase': 'Repeat_Purchase'
    }, inplace=True)

    df_funnel.rename(columns={
        'installs': 'Installs',
        'repeat_purchase': 'Repeat_Purchase'
    }, inplace=True)

    # Calculate CAC
    df_campaign['CAC'] = df_campaign['Spend'] / df_campaign['Conversions']
    avg_cac = df_campaign['CAC'].mean()

    # Calculate ROAS
    df_campaign['ROAS'] = df_campaign['Revenue'] / df_campaign['Spend']
    avg_roas = df_campaign['ROAS'].mean()

    # Retention rate
    retention_rate = df_funnel['Repeat_Purchase'].sum() / df_funnel['Installs'].sum()

    insights = {
        "funnel": {
            "avg_cac": round(avg_cac, 2),
            "avg_roas": round(avg_roas, 2),
            "retention_rate": round(retention_rate, 2)
        }
    }

    with open(out_path, "w") as f:
        json.dump(insights, f, indent=4)

    print(f"✅ D2C insights saved to {out_path}")
    return insights


if __name__ == "__main__":
    # Load the single sheet
    df = pd.read_excel("data/Kasparro_Phase5_D2C_Synthetic_Dataset.xlsx", sheet_name="Sheet1")

    # Use same df for campaign & funnel
    calculate_funnel_metrics(df, df)
    print("✅ D2C insights calculated successfully")
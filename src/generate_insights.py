import pandas as pd
from textblob import TextBlob

def generate_insights(dataset_path="outputs/combined_apps.csv"):
    """
    Generate insights from merged app dataset.
    Automatically detects review column and calculates sentiment.
    """

    # Load dataset
    df = pd.read_csv(dataset_path)
    print("Columns in dataset:", list(df.columns))

    # Detect review column
    possible_review_cols = ['Review', 'review', 'Text', 'text', 'content', 'Translated_Review']
    review_col = next((col for col in df.columns if col in possible_review_cols), None)
    
    if review_col is None:
        raise ValueError(
            "No review column found in dataset. Expected one of: " + ", ".join(possible_review_cols)
        )

    # Ensure all text entries are strings
    df[review_col] = df[review_col].astype(str)

    # Calculate sentiment using TextBlob
    df['Sentiment'] = df[review_col].apply(lambda x: TextBlob(x).sentiment.polarity)
    df['Sentiment_Label'] = df['Sentiment'].apply(
        lambda x: 'Positive' if x > 0 else ('Negative' if x < 0 else 'Neutral')
    )

    # Example insights
    insights = {}
    insights['sentiment_distribution'] = df['Sentiment_Label'].value_counts(normalize=True).to_dict()
    insights['average_rating'] = df['Rating'].mean() if 'Rating' in df.columns else None

    print("\n--- Insights ---")
    for key, value in insights.items():
        print(f"{key}: {value}")

    # Optional: save updated dataset with sentiment
    df.to_csv("outputs/combined_apps_with_sentiment.csv", index=False)
    print("\n✅ Dataset with sentiment saved to outputs/combined_apps_with_sentiment.csv")

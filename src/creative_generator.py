import os
import json
from google import genai
from google.genai.errors import APIError

# Load API key from environment variable
API_KEY = os.getenv("GENAI_API_KEY")
if not API_KEY:
    print("⚠️ WARNING: GENAI_API_KEY environment variable not set. Using placeholder key.")

try:
    client = genai.Client(api_key=API_KEY)
except Exception as e:
    print(f"❌ Could not initialize Gemini client: {e}")


def generate_creatives_gemini(insights_file="outputs/d2c_insights.json",
                              out_path="outputs/creative_outputs.json"):

    if not os.path.exists(insights_file):
        print(f"❌ Insights file not found at {insights_file}. Please run d2c_insights first.")
        return

    # Load insights
    try:
        with open(insights_file, "r") as f:
            insights = json.load(f)
    except json.JSONDecodeError:
        print(f"❌ Could not parse JSON from {insights_file}.")
        return

    # Extract funnel metrics safely
    funnel = insights.get("funnel", {})
    avg_cac = funnel.get("avg_cac")
    avg_roas = funnel.get("avg_roas")
    retention_rate = funnel.get("retention_rate")

    if avg_cac is None or avg_roas is None or retention_rate is None:
        print("❌ JSON file is missing expected 'funnel' keys (avg_cac, avg_roas, retention_rate).")
        return

    prompt = f"""
Based on these D2C funnel insights:
- Customer Acquisition Cost (CAC): ${avg_cac}
- Return on Ad Spend (ROAS): {avg_roas}x
- Customer Retention Rate: {retention_rate * 100:.0f}%

Generate:
1. An ad headline for a D2C brand
2. A meta description for SEO
3. A product detail page (PDP) text

Format the output clearly with numbered sections. Do not include any introductory or concluding sentences.
"""

    print("🔹 Sending request to Gemini...")

    response = None
    generated_text = None

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[prompt],
            config={
                "temperature": 0.7,
                "max_output_tokens": 500
            }
        )
        generated_text = getattr(response, "text", None)

    except APIError as e:
        print(f"❌ Gemini API Error: {e}")
        return
    except Exception as e:
        print(f"❌ Unexpected error during API call: {e}")
        return

    if not generated_text:
        print("❌ Generation returned empty text. This can be caused by a safety block or API failure.")
        
        # Robust safety block check
        prompt_feedback = getattr(response, "prompt_feedback", None)
        if prompt_feedback:
            block_reason = getattr(prompt_feedback, "block_reason", None)
            if block_reason and getattr(block_reason, "name", None) != "BLOCK_REASON_UNSPECIFIED":
                print(f"   - **Safety Block Detected:** Reason: {block_reason.name}")

        return

    # Save results
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        json.dump({"creative_outputs": generated_text}, f, indent=4)

    print(f"✅ Creative outputs saved to {out_path}")
    print("\n🔹 Preview:\n")
    print(generated_text[:500] + "..." if len(generated_text) > 500 else generated_text)

    return generated_text


if __name__ == "__main__":
    generate_creatives_gemini()

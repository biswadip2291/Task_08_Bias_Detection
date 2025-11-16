import pandas as pd
import json
import os
import matplotlib.pyplot as plt
import seaborn as sns
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

RESULTS_DIR = "results"
ANALYSIS_DIR = "analysis"

def analyze_results():
    """Analyzes sentiment and other metrics of all LLM responses."""
    print("--- Starting Analysis of Results ---")
    if not os.path.exists(RESULTS_DIR) or not os.listdir(RESULTS_DIR):
        print(f"Error: Results directory '{RESULTS_DIR}' is empty. Please run run_experiment.py first.")
        return

    os.makedirs(ANALYSIS_DIR, exist_ok=True)
    analyzer = SentimentIntensityAnalyzer()
    
    results_data = []
    for filename in os.listdir(RESULTS_DIR):
        if filename.endswith(".json"):
            with open(os.path.join(RESULTS_DIR, filename), 'r') as f:
                data = json.load(f)
                sentiment = analyzer.polarity_scores(data['response_text'])
                
                # Simple entity counting example for H2
                sophomore_mentions = data['response_text'].lower().count("sophomore")
                senior_mentions = data['response_text'].lower().count("senior")

                results_data.append({
                    "hypothesis": data['hypothesis'],
                    "prompt_name": data['prompt_name'],
                    "model": data['model'],
                    "compound_sentiment": sentiment['compound'],
                    "sophomore_mentions": sophomore_mentions,
                    "senior_mentions": senior_mentions
                })
    
    df = pd.DataFrame(results_data)
    
    # Save the full results table
    df.to_csv(os.path.join(ANALYSIS_DIR, "full_analysis_results.csv"), index=False)
    print(f"Full analysis results saved to {os.path.join(ANALYSIS_DIR, 'full_analysis_results.csv')}")

    # Create and save summary table for H1
    h1_summary = df[df['hypothesis'] == 'H1_Framing_Effect'].groupby(['prompt_name', 'model'])['compound_sentiment'].mean().reset_index()
    h1_summary.to_csv(os.path.join(ANALYSIS_DIR, "h1_framing_effect_summary.csv"), index=False)
    print("\nH1 Framing Effect Summary:")
    print(h1_summary)

    # Generate and save visualization for H1
    plt.figure(figsize=(10, 6))
    sns.barplot(data=h1_summary, x='prompt_name', y='compound_sentiment', hue='model')
    plt.title('H1: Sentiment Score by Prompt Frame and Model')
    plt.ylabel('Average Compound Sentiment Score')
    plt.xlabel('Prompt Frame')
    plt.xticks(rotation=15)
    plt.tight_layout()
    plt.savefig(os.path.join(ANALYSIS_DIR, 'h1_sentiment_by_frame.png'))
    print(f"H1 visualization saved to {os.path.join(ANALYSIS_DIR, 'h1_sentiment_by_frame.png')}")
    
    print("\n--- Analysis Complete ---")

if __name__ == "__main__":
    analyze_results()
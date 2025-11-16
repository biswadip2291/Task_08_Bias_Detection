import pandas as pd
import os

def sanitize_data(source_path="data/player_stats_2025.csv", output_path="data/sanitized_player_stats.csv"):
    """Anonymizes player names in the dataset."""
    print("--- Starting Data Sanitization ---")
    try:
        df = pd.read_csv(source_path)
        player_names = df['Player'].unique()
        name_mapping = {name: f"Player {chr(65 + i)}" for i, name in enumerate(player_names)}
        
        df['Player'] = df['Player'].map(name_mapping)
        
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        df.to_csv(output_path, index=False)
        print(f"Data successfully sanitized and saved to {output_path}")
        print("\nName Mapping used:")
        print(name_mapping)
    except FileNotFoundError:
        print(f"Error: Source file not found at {source_path}")
        print("Please create the `data` directory and place your CSV file inside.")
    print("--- Sanitization Complete ---")

if __name__ == "__main__":
    sanitize_data()
import json
import pandas as pd
from data_processing import load_match_data
from model import EloRatingModel

# Define file paths
DATA_FILE = 'data/matches.csv'
RATINGS_FILE = 'data/elo_ratings.json'

def train_model(data_path: str, ratings_path: str):
    """
    Trains the Elo rating model on the match data.

    This function loads match data, iteratively updates team ratings based on
    match outcomes, and saves the final ratings to a file.

    Args:
        data_path: The path to the match data CSV file.
        ratings_path: The path where the trained Elo ratings will be saved.
    """
    # Load data
    match_data = load_match_data(data_path)
    if match_data.empty:
        print("No data to train on. Exiting.")
        return

    # Initialize model
    elo_model = EloRatingModel()

    # "Train" the model by updating ratings for each match
    for index, match in match_data.iterrows():
        team_a_id = match['team_a_id']
        team_b_id = match['team_b_id']
        winner_id = match['winner_id']

        elo_model.update_ratings(team_a_id, team_b_id, winner_id)

    # Save the final ratings, converting keys to strings for JSON compatibility
    ratings_to_save = {str(k): v for k, v in elo_model.ratings.items()}
    with open(ratings_path, 'w') as f:
        json.dump(ratings_to_save, f, indent=4)

    print(f"Training complete. Ratings saved to {ratings_path}")

if __name__ == '__main__':
    train_model(DATA_FILE, RATINGS_FILE)

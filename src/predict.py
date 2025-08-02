import json
import sys
from model import EloRatingModel

RATINGS_FILE = 'data/elo_ratings.json'

def predict_match(team_a_id: int, team_b_id: int, ratings_path: str):
    """
    Predicts the win rate for a match between two teams using trained Elo ratings.

    Args:
        team_a_id: The ID of the first team.
        team_b_id: The ID of the second team.
        ratings_path: The path to the saved Elo ratings JSON file.
    """
    # Load the trained ratings
    try:
        with open(ratings_path, 'r') as f:
            ratings = json.load(f)
    except FileNotFoundError:
        print(f"Error: Ratings file not found at {ratings_path}. Please train the model first.")
        return

    # Initialize the model and set its ratings
    elo_model = EloRatingModel()
    # Convert string keys from JSON back to int for model usage
    elo_model.ratings = {int(k): v for k, v in ratings.items()}

    # Predict win rate
    win_rate_a = elo_model.predict_win_rate(team_a_id, team_b_id)
    win_rate_b = 1 - win_rate_a

    print(f"Match Prediction:")
    print(f"  Team {team_a_id}: {win_rate_a:.2%} win rate")
    print(f"  Team {team_b_id}: {win_rate_b:.2%} win rate")

if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("Usage: python src/predict.py <team_a_id> <team_b_id>")
        sys.exit(1)

    try:
        team_a = int(sys.argv[1])
        team_b = int(sys.argv[2])
    except ValueError:
        print("Error: Team IDs must be integers.")
        sys.exit(1)

    predict_match(team_a, team_b, RATINGS_FILE)

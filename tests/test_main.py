import unittest
import pandas as pd
import os
import sys

# Add src to the Python path to import modules from src
# This allows the test script to find the modules in the 'src' directory
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.data_processing import load_match_data
from src.model import EloRatingModel

class TestDataProcessing(unittest.TestCase):

    def setUp(self):
        """Set up a temporary CSV file for testing."""
        self.test_csv_path = 'test_matches.csv'
        data = {'team_a_id': [1], 'team_b_id': [2], 'winner_id': [1]}
        # We are in the 'tests' directory, so let's create the test file here.
        # When running tests, the current working directory is usually the root.
        # To be safe, let's join with the directory of this test file.
        self.test_csv_path = os.path.join(os.path.dirname(__file__), self.test_csv_path)
        pd.DataFrame(data).to_csv(self.test_csv_path, index=False)

    def tearDown(self):
        """Remove the temporary CSV file."""
        if os.path.exists(self.test_csv_path):
            os.remove(self.test_csv_path)

    def test_load_match_data_success(self):
        """Test that data is loaded successfully into a DataFrame."""
        df = load_match_data(self.test_csv_path)
        self.assertIsInstance(df, pd.DataFrame)
        self.assertFalse(df.empty)

    def test_load_match_data_file_not_found(self):
        """Test that an empty DataFrame is returned for a non-existent file."""
        df = load_match_data('non_existent_file.csv')
        self.assertTrue(df.empty)

class TestEloRatingModel(unittest.TestCase):

    def setUp(self):
        """Initialize a new EloRatingModel for each test."""
        self.elo_model = EloRatingModel(k_factor=32, default_rating=1500)

    def test_get_rating_new_team(self):
        """Test that a new team gets the default rating."""
        rating = self.elo_model.get_rating(999) # A team not in the ratings
        self.assertEqual(rating, 1500)

    def test_predict_win_rate_equal_ratings(self):
        """Test win rate prediction for teams with equal ratings."""
        self.elo_model.ratings = {1: 1500, 2: 1500}
        win_rate = self.elo_model.predict_win_rate(1, 2)
        self.assertAlmostEqual(win_rate, 0.5)

    def test_predict_win_rate_unequal_ratings(self):
        """Test win rate prediction for teams with unequal ratings."""
        self.elo_model.ratings = {1: 1600, 2: 1500}
        win_rate = self.elo_model.predict_win_rate(1, 2)
        # Expected = 1 / (1 + 10^((1500 - 1600) / 400)) = 1 / (1 + 10^(-0.25)) ~= 0.64
        self.assertAlmostEqual(win_rate, 0.64, places=2)

    def test_update_ratings_winner_a(self):
        """Test rating updates when team A wins."""
        self.elo_model.ratings = {1: 1500, 2: 1500}
        self.elo_model.update_ratings(1, 2, winner_id=1)

        # Expected outcome for team A: 1500 + 32 * (1 - 0.5) = 1516
        # Expected outcome for team B: 1500 + 32 * (0 - 0.5) = 1484
        self.assertAlmostEqual(self.elo_model.get_rating(1), 1516)
        self.assertAlmostEqual(self.elo_model.get_rating(2), 1484)

    def test_update_ratings_winner_b(self):
        """Test rating updates when team B wins."""
        self.elo_model.ratings = {1: 1500, 2: 1500}
        self.elo_model.update_ratings(1, 2, winner_id=2)

        # Expected outcome for team A: 1500 + 32 * (0 - 0.5) = 1484
        # Expected outcome for team B: 1500 + 32 * (1 - 0.5) = 1516
        self.assertAlmostEqual(self.elo_model.get_rating(1), 1484)
        self.assertAlmostEqual(self.elo_model.get_rating(2), 1516)

if __name__ == '__main__':
    unittest.main()

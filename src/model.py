import math

class EloRatingModel:
    """
    A class to calculate and update Elo ratings for teams.
    """
    def __init__(self, k_factor=32, default_rating=1500):
        """
        Initializes the EloRatingModel.

        Args:
            k_factor: The K-factor, which determines the sensitivity of rating updates.
            default_rating: The rating assigned to a team that has not been rated before.
        """
        self.k_factor = k_factor
        self.default_rating = default_rating
        self.ratings = {}

    def get_rating(self, team_id):
        """
        Gets the rating for a team, returning the default if the team is not found.
        """
        return self.ratings.get(team_id, self.default_rating)

    def predict_win_rate(self, team_a_id, team_b_id):
        """
        Predicts the win probability for team A against team B.
        """
        rating_a = self.get_rating(team_a_id)
        rating_b = self.get_rating(team_b_id)

        expected_a = 1 / (1 + 10**((rating_b - rating_a) / 400))
        return expected_a

    def update_ratings(self, team_a_id, team_b_id, winner_id):
        """
        Updates the ratings of two teams based on a match outcome.
        """
        rating_a = self.get_rating(team_a_id)
        rating_b = self.get_rating(team_b_id)

        expected_a = self.predict_win_rate(team_a_id, team_b_id)
        expected_b = 1 - expected_a

        if winner_id == team_a_id:
            actual_a = 1
            actual_b = 0
        else:
            actual_a = 0
            actual_b = 1

        new_rating_a = rating_a + self.k_factor * (actual_a - expected_a)
        new_rating_b = rating_b + self.k_factor * (actual_b - expected_b)

        self.ratings[team_a_id] = new_rating_a
        self.ratings[team_b_id] = new_rating_b

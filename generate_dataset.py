import csv
import random
import math
import os

def generate_synthetic_data(num_teams=20, num_matches=1000, output_path='data/matches.csv'):
    """
    Generates a synthetic dataset of matches.

    Each team has a "true skill" value, which is used to determine match outcomes.
    The winner is determined probabilistically based on the difference in skill.
    """
    team_ids = list(range(1, num_teams + 1))

    # Assign a random "true skill" to each team.
    # This is hidden from the model, which only sees the match outcomes.
    team_skills = {team_id: random.uniform(1000, 2000) for team_id in team_ids}

    matches = []
    for _ in range(num_matches):
        team_a_id, team_b_id = random.sample(team_ids, 2)

        skill_a = team_skills[team_a_id]
        skill_b = team_skills[team_b_id]

        # Probability of team A winning, based on skill difference (logistic function)
        prob_a_wins = 1 / (1 + math.exp((skill_b - skill_a) / 400))

        if random.random() < prob_a_wins:
            winner_id = team_a_id
        else:
            winner_id = team_b_id

        matches.append({
            'team_a_id': team_a_id,
            'team_b_id': team_b_id,
            'winner_id': winner_id,
        })

    # Create directory if it doesn't exist
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Write to CSV
    with open(output_path, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['team_a_id', 'team_b_id', 'winner_id'])
        writer.writeheader()
        writer.writerows(matches)

    print(f"Generated {num_matches} matches and saved to {output_path}")

if __name__ == '__main__':
    generate_synthetic_data()

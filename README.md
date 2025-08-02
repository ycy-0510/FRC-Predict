# RL Win Rate Prediction Model

This project implements a simple reinforcement learning model to predict the win rate of teams in a competitive setting. The model is based on the Elo rating system, where team ratings are updated based on match outcomes.

## Features

-   **Synthetic Data Generation:** Includes a script to create a sample dataset of matches.
-   **Elo-based RL Model:** Uses the Elo algorithm to learn team strengths from historical data.
-   **Training Pipeline:** A script to "train" the model by processing match history.
-   **Prediction Script:** A command-line tool to predict the win rate for a new match.
-   **Unit Tests:** Comes with a suite of tests to ensure correctness.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd <repository-name>
    ```

2.  **Install dependencies:**
    This project requires Python 3 and `pandas`. You can install the necessary packages using `pip` and the provided `requirements.txt` file.
    ```bash
    pip install -r requirements.txt
    ```

## Usage

The project is divided into a few key scripts that you can run from the command line.

### 1. Generate Synthetic Data (Optional)

If you want to generate a new synthetic dataset, you can run the `generate_dataset.py` script. This will create a `matches.csv` file in the `data/` directory.

```bash
python3 generate_dataset.py
```

### 2. Train the Model

To train the Elo rating model, run the `train.py` script. This will process the `data/matches.csv` file and save the learned team ratings to `data/elo_ratings.json`.

```bash
python3 src/train.py
```

### 3. Make Predictions

Once the model is trained, you can predict the win rate for a match between two teams using the `predict.py` script. You need to provide the IDs of the two teams as command-line arguments.

```bash
python3 src/predict.py <team_a_id> <team_b_id>
```

For example, to predict the outcome of a match between team 1 and team 2:

```bash
python3 src/predict.py 1 2
```

## Running Tests

To run the unit tests, execute the `test_main.py` script from the root of the project.

```bash
python3 tests/test_main.py
```

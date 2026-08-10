from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import random

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.tree import DecisionTreeClassifier


def analyze_kart_race(frame: pd.DataFrame) -> dict[str, object]:
    lap_columns = [column for column in frame.columns if column.startswith("lap_")]
    melted = frame.melt(id_vars=["driver"], value_vars=lap_columns, var_name="lap", value_name="time_seconds")
    best_row = melted.loc[melted["time_seconds"].idxmin()]
    ranking = frame.assign(total_time=frame[lap_columns].sum(axis=1)).sort_values("total_time")
    lap_means = melted.groupby("lap", as_index=False)["time_seconds"].mean().sort_values("time_seconds")
    return {
        "best_lap_driver": best_row["driver"],
        "best_lap": best_row["lap"],
        "best_time_seconds": float(best_row["time_seconds"]),
        "ranking": ranking[["driver", "total_time"]].reset_index(drop=True),
        "fastest_average_lap": lap_means.iloc[0]["lap"],
    }


def tic_tac_toe_winner(board: list[list[str]]) -> str | None:
    lines = board + [list(column) for column in zip(*board, strict=True)]
    lines.append([board[0][0], board[1][1], board[2][2]])
    lines.append([board[0][2], board[1][1], board[2][0]])
    for line in lines:
        if line[0] != " " and line.count(line[0]) == 3:
            return line[0]
    return None


@dataclass
class Flight:
    flight_id: str
    aircraft_type: str
    fuel_level: int
    flight_minutes: int
    passengers: int


def prioritize_landings(flights: list[Flight]) -> pd.DataFrame:
    frame = pd.DataFrame([flight.__dict__ for flight in flights])
    frame["priority_score"] = (
        (100 - frame["fuel_level"]) * 0.6
        + frame["flight_minutes"] * 0.2
        + frame["passengers"] * 0.1
        + frame["aircraft_type"].map({"passenger": 12, "cargo": 6})
    )
    return frame.sort_values("priority_score", ascending=False).reset_index(drop=True)


def build_dino_training_frame(seed: int = 42, rows: int = 180) -> pd.DataFrame:
    rng = random.Random(seed)
    samples = []
    for _ in range(rows):
        obstacle_distance = rng.randint(20, 220)
        obstacle_height = rng.randint(10, 90)
        speed = rng.randint(8, 20)
        should_jump = int(obstacle_distance < (speed * 8) and obstacle_height > 20)
        samples.append(
            {
                "obstacle_distance": obstacle_distance,
                "obstacle_height": obstacle_height,
                "speed": speed,
                "jump": should_jump,
            }
        )
    return pd.DataFrame(samples)


def train_dino_policy(frame: pd.DataFrame) -> tuple[DecisionTreeClassifier, float]:
    X = frame[["obstacle_distance", "obstacle_height", "speed"]]
    y = frame["jump"]
    model = DecisionTreeClassifier(max_depth=4, random_state=42)
    model.fit(X, y)
    accuracy = model.score(X, y)
    return model, float(accuracy)


def save_priority_plot(frame: pd.DataFrame, output_path: str | Path) -> Path:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(frame["flight_id"], frame["priority_score"], color="#c53030")
    ax.set_title("Landing priority score by flight")
    ax.set_xlabel("Flight")
    ax.set_ylabel("Priority score")
    fig.tight_layout()
    fig.savefig(path, dpi=200, bbox_inches="tight")
    plt.close(fig)
    return path

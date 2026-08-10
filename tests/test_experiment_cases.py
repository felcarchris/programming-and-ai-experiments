from pathlib import Path

import pandas as pd

from src.experiment_cases import (
    Flight,
    analyze_kart_race,
    build_dino_training_frame,
    prioritize_landings,
    save_priority_plot,
    tic_tac_toe_winner,
    train_dino_policy,
)


def test_kart_and_tic_tac_toe_cases() -> None:
    frame = pd.DataFrame(
        {
            "driver": ["Ana", "Beto"],
            "lap_1": [62.1, 63.0],
            "lap_2": [61.7, 62.8],
            "lap_3": [61.2, 62.5],
        }
    )
    analysis = analyze_kart_race(frame)
    winner = tic_tac_toe_winner([["X", "X", "X"], ["O", " ", "O"], [" ", " ", " "]])

    assert analysis["best_lap_driver"] == "Ana"
    assert winner == "X"


def test_airport_and_dino_cases(tmp_path: Path) -> None:
    priorities = prioritize_landings(
        [
            Flight("F1", "passenger", 22, 120, 160),
            Flight("F2", "cargo", 40, 90, 4),
            Flight("F3", "passenger", 18, 110, 140),
        ]
    )
    plot_path = save_priority_plot(priorities, tmp_path / "priority.png")
    frame = build_dino_training_frame()
    _, accuracy = train_dino_policy(frame)

    assert priorities.iloc[0]["flight_id"] in {"F1", "F3"}
    assert plot_path.exists()
    assert accuracy >= 0.9

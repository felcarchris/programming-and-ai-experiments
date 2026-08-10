from __future__ import annotations

import json
from pathlib import Path
import textwrap


PROJECT_ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK_PATH = PROJECT_ROOT / "notebooks" / "programming_and_ai_experiments_case_study.ipynb"


def markdown_cell(cell_id: str, source: str) -> dict:
    return {"cell_type": "markdown", "id": cell_id, "metadata": {}, "source": [line + "\n" for line in textwrap.dedent(source).strip("\n").splitlines()]}


def code_cell(cell_id: str, source: str) -> dict:
    return {"cell_type": "code", "id": cell_id, "execution_count": None, "metadata": {}, "outputs": [], "source": [line + "\n" for line in textwrap.dedent(source).strip("\n").splitlines()]}


cells = [
    markdown_cell("intro", "# Programming and AI Experiments Case Study\n\nEste notebook reorganiza o material original em três trilhas: exercícios introdutórios, lógica de priorização e um microprotótipo de decisão para o Dino."),
    code_cell("setup", """
from pathlib import Path
import sys

PROJECT_ROOT = Path.cwd().resolve()
if PROJECT_ROOT.name == "notebooks":
    PROJECT_ROOT = PROJECT_ROOT.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.append(str(PROJECT_ROOT))
FIGURES_DIR = PROJECT_ROOT / "reports" / "figures"
FIGURES_DIR.mkdir(parents=True, exist_ok=True)
"""),
    code_cell("imports", """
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
"""),
    markdown_cell("kart", "## 1. Kart race exercise"),
    code_cell("kart-run", """
kart_frame = pd.read_csv(PROJECT_ROOT / 'data' / 'raw' / 'kart_lap_times.csv')
kart_analysis = analyze_kart_race(kart_frame)
display(kart_frame)
display(kart_analysis['ranking'])
print({key: value for key, value in kart_analysis.items() if key != 'ranking'})
"""),
    markdown_cell("tic", "## 2. Tic-tac-toe winner detection"),
    code_cell("tic-run", """
board = [['X', 'X', 'X'], ['O', ' ', 'O'], [' ', ' ', ' ']]
print({'board': board, 'winner': tic_tac_toe_winner(board)})
"""),
    markdown_cell("tower", "## 3. Airport control prioritization"),
    code_cell("tower-run", """
priorities = prioritize_landings([
    Flight('F1', 'passenger', 22, 120, 160),
    Flight('F2', 'cargo', 40, 90, 4),
    Flight('F3', 'passenger', 18, 110, 140),
    Flight('F4', 'cargo', 35, 140, 3),
])
plot_path = save_priority_plot(priorities, FIGURES_DIR / 'airport_priority_scores.png')
display(priorities)
plot_path
"""),
    markdown_cell("dino", "## 4. Dino decision prototype"),
    code_cell("dino-run", """
dino_frame = build_dino_training_frame()
model, accuracy = train_dino_policy(dino_frame)
sample_prediction = model.predict([[45, 55, 12]])[0]
display(dino_frame.head())
print({'training_accuracy': round(accuracy, 3), 'sample_prediction_jump': int(sample_prediction)})
"""),
]

NOTEBOOK_PATH.parent.mkdir(parents=True, exist_ok=True)
NOTEBOOK_PATH.write_text(
    json.dumps(
        {
            "cells": cells,
            "metadata": {
                "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                "language_info": {"name": "python", "version": "3.10"},
            },
            "nbformat": 4,
            "nbformat_minor": 5,
        },
        ensure_ascii=False,
        indent=2,
    )
    + "\n",
    encoding="utf-8",
)

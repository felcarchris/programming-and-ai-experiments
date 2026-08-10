from __future__ import annotations

from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"


def write_kart_sample() -> Path:
    frame = pd.DataFrame(
        {
            "driver": ["Ana", "Beto", "Caio", "Duda", "Eli", "Fabi"],
            "lap_1": [62.1, 63.0, 61.9, 62.8, 63.4, 62.5],
            "lap_2": [61.7, 62.8, 61.5, 62.6, 63.1, 62.3],
            "lap_3": [61.2, 62.5, 61.4, 62.2, 62.8, 62.0],
            "lap_4": [61.5, 62.4, 61.6, 62.1, 62.7, 62.2],
        }
    )
    path = RAW_DIR / "kart_lap_times.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(path, index=False)
    return path


if __name__ == "__main__":
    write_kart_sample()

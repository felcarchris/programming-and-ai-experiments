# Programming and AI Experiments

## Overview
This repository groups small exploratory notebooks that mix introductory programming practice with lightweight AI experimentation.

## Why this collection exists
- some source notebooks are interesting as learning artifacts but too mixed or early-stage for dedicated repositories
- keeping them together makes their exploratory nature explicit
- the collection preserves original ideas while leaving room for later refactoring into cleaner prototypes

## Current contents
- `Copy of Untitled1.ipynb` -> preserved as `notebooks/original/dino_ai_and_intro_programming_original.ipynb`

## Source notes
- `Trabalho  Analise preditiva 2025` was reviewed and identified as an extensionless duplicate of the same Dino notebook content, so it is documented through the canonical preserved copy above

## Positioning
Materials here are presented as exploratory experiments. A notebook should move into a dedicated repository only
when it has clearer scope, cleaner structure and reproducible execution.

## Repository structure
```text
programming-and-ai-experiments/
|-- README.md
|-- .gitignore
|-- notebooks/
|   `-- original/
|       `-- dino_ai_and_intro_programming_original.ipynb
|-- docs/
|   `-- dino_ai_and_intro_programming_assessment.md
|-- data/
|   |-- raw/
|   |   `-- .gitkeep
|   `-- processed/
|       `-- .gitkeep
`-- reports/
    `-- .gitkeep
```

## Publishing guidance
- keep mixed exploratory notebooks here when they combine notes, heuristics and partial implementations
- preserve original notebook context before attempting cleanup
- document scope limitations clearly so experiments are not oversold as finished systems

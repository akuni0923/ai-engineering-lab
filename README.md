# AI Engineering Lab

A personal study repository for building software engineering and AI fundamentals through hands-on Python practice, debugging, and independent assessments.

## AI Engineering Foundation

1. P01 · Programming & Computer Science
2. P02 · Mathematics & Data Analysis
3. P03 · Machine Learning
4. P04 · Deep Learning & Computer Vision
5. P05 · Applied AI & Medical AI

Software engineering, technical English, and research skills develop throughout the roadmap.

## Study workflow

Explain the concept, implement it independently, debug and verify the result, and record what needs review. Use AI for hints and feedback during study. Keep assisted revisions and independent assessments distinct.

## Learning records

- Use the Notion **AI Engineering Learning Hub** for module status, resources, project requirements, and skill evidence. Link a module's evidence to its repository file, test result, or experiment record.
- Use the private Excel **AI Engineering Study Planner** to record study minutes and revise weekly hours. Enter the same Module ID in Excel and Notion. Add a Project ID only when that session contributes to the project.
- Keep code, technical notes, tests, and reproducible experiments here. Put the Module ID in the note or dated log that links the work. `PY01` maps to the existing `01-variables-and-data-types` note and exercise.
- In a technical note, capture the reasoning, a reproducible example, and the limits of the verification. For an experiment, record the run command, environment, data provenance and split, configuration or seed, metrics, and one failure case when available.
- Add a topic directory when work begins. Keep datasets, credentials, checkpoints, private schedules, and the Excel workbook outside the public record.
- Create separate repositories for substantial projects when implementation begins. Use `PRJ01` (AI Dataset Inspector), `PRJ02` (Demand Forecasting Lab), and `PRJ03` (MedVision Lab) to link the eventual repositories back to the hub.

## Development environment

Python 3.12.16 on macOS, with Git and VS Code. The local virtual environment is `ai-lab-env/`. The current exercises use no third-party packages.

```sh
source ai-lab-env/bin/activate
python 01-python/exercises/01-variables-and-data-types.py
```

## Repository structure

- [`01-python/`](01-python/README.md) — Python curriculum, notes, and exercises
- [`learning-logs/`](learning-logs/) — dated assessments and reflections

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
- Keep code, technical notes, tests, and reproducible experiments here. Put the canonical Module ID, such as `ML15`, in the note, experiment record, or dated log that links the work.
- In a technical note, capture the reasoning, a reproducible example, and the limits of the verification. For an experiment, record the run command, environment, data provenance and split, configuration or seed, metrics, and one failure case when available.

For new learning files, use a lowercase Module ID and a short kebab-case topic in the filename, for example `05-machine-learning/experiments/ml15-data-leakage.md`. Keep dated logs as `learning-logs/YYYY-MM-DD.md` and link to the work with relative paths. The existing PY01 files retain their names and paths. Use the [DAY 01 log](learning-logs/2026-11-27.md) as the existing Notion evidence entry.

For new Notion evidence, link to the committed file's GitHub permalink once that commit is available on the remote. You can press `y` from the file view to get the permalink. If an established evidence file moves later, check the Notion link and the README and log links together. [GitHub Docs](https://docs.github.com/en/repositories/working-with-files/using-files/getting-permanent-links-to-files)

## Repository structure

The tracked learning directories today are [`01-python/`](01-python/README.md), with `notes/` and `exercises/`, and [`learning-logs/`](learning-logs/) for dated assessments and reflections. Open the repository root in VS Code. Create each study area and its subdirectories as work begins.

| Study area | Curriculum | Subdirectories to add when useful |
|---|---|---|
| `01-python/` | P01 · PY | `notes/`, `exercises/`, `tests/` |
| `02-computer-science/` | P01 · CS | `notes/`, `exercises/` for algorithms and data structures |
| `03-mathematics/` | P02 · MA | `notes/` for derivations, `exercises/` for numerical checks |
| `04-data-analysis/` | P02 · DA | `notebooks/` for EDA, `scripts/` for repeatable processing |
| `05-machine-learning/` | P03 · ML | `scripts/`, `experiments/` for split, metrics, and error analysis |
| `06-deep-learning/` | P04 · DL, PT | `notes/`, `exercises/` for gradients and training loops, `experiments/` for runs |
| `07-computer-vision/` | P04 · CV | `exercises/` for image operations, `experiments/` for evaluation |
| `08-medical-ai/` | P05 · MD | `notes/` for provenance, license, and limits, `experiments/` for evaluation |
| `09-software-engineering/` | P01 · SE and later practice | `notes/`, `exercises/` for Git, CLI, APIs, and testing |
| `10-llm-and-nlp/` | Post-Foundation | `notes/`, `scripts/`, `experiments/` for prompts and evaluation |

File Foundation work by its Module ID even when it uses skills from another area. For example, MD10 stays under Medical AI. Link to reusable notes or scripts from the other area when needed.

## Development environment

Python 3.12.16 on macOS, with Git and VS Code. The local virtual environment is `ai-lab-env/`. The current exercises use no third-party packages.

In VS Code, run **Python: Select Interpreter** and select `ai-lab-env/bin/python` for this workspace. [VS Code Python environments](https://code.visualstudio.com/docs/python/environments)

```sh
source ai-lab-env/bin/activate
python 01-python/exercises/01-variables-and-data-types.py
```

## Independent projects

Create each project as a sibling repository when implementation starts. Keep its source, tests, dependency files, and experiment records in that repository. Link its GitHub URL in Notion's project record when the remote exists, and use the corresponding Project ID in Excel study entries.

| Project | Sibling repository | Environment focus |
|---|---|---|
| PRJ01 · AI Dataset Inspector | `ai-dataset-inspector/` | Start with Python 3.12 and the standard library. Declare any added dependencies. |
| PRJ02 · Demand Forecasting Lab | `demand-forecasting-lab/` | Record the resolved data and scikit-learn dependencies used for the evaluation. |
| PRJ03 · MedVision Lab | `medvision-lab/` | Record the resolved PyTorch and inference dependencies, Python version, and device used for verified runs. |

Create a local `.venv/` in each project with its supported Python version (`python3 -m venv .venv` when `python3` points to that version). Select that project's `.venv/bin/python` in its VS Code workspace. Give each project its own `.gitignore` and record setup and run commands in its README. Track only the dependency approach the project uses, such as a pinned `requirements.txt` or a `pyproject.toml` with the lockfile from its chosen tool. [Python virtual environments](https://docs.python.org/3.12/library/venv.html)

## Local data and generated files

Keep private records outside Git, including personal schedules and the Excel planner. Store dataset downloads in `data/` or `datasets/`, model files in `checkpoints/`, and generated reports, plots, and logs in `outputs/` or `runs/`. Keep public dataset descriptions, reproducible commands, and reviewed summaries in tracked notes or experiment records. Use synthetic, non-sensitive examples in `tests/fixtures/` when tests require them.

Review `git status --short` and the staged diff before publishing. Ignore rules apply to untracked files. [Git ignore documentation](https://git-scm.com/docs/gitignore)

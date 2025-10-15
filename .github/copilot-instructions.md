<!--
Guiding AI coding agents for the "project2-charlie-koebele" repository.
Keep this short, actionable and rooted in discoverable repository facts.
--> 

# Copilot instructions — project2-charlie-koebele

Purpose: Give an AI coding agent the minimal, repository-specific context needed to make safe, useful edits to this project.

1. Big picture
- This is a small, notebook-first data analysis project based on the German Credit dataset (ARFF) located at `data/dataset_31_credit-g.arff`.
- Primary work lives in `notebooks/project2_german_credit.ipynb`. There are no Python modules or tests present; `source_code/` and `src/` are currently empty.

2. Key files and patterns
- `requirements.txt` lists runtime dependencies: pandas, numpy, scikit-learn, scipy, matplotlib, ipykernel, liac-arff. Use these when creating virtual envs or Docker images.
- Data is provided as an ARFF file. Use `liac-arff` or convert to CSV before large-scale processing.
- Notebooks are the canonical source of analysis and results. Avoid making non-trivial changes directly to notebooks unless you preserve outputs and kernel metadata.

3. Common developer workflows (explicit commands)
- Create a virtual environment and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

- Start a notebook server to run or edit `project2_german_credit.ipynb`:

```bash
jupyter lab notebooks/project2_german_credit.ipynb
# or
jupyter notebook notebooks/project2_german_credit.ipynb
```

4. Data access example (ARFF)
- Minimal Python snippet an agent can use in the repo to load the dataset:

```python
import liac_arff
from pathlib import Path

data_path = Path('data/dataset_31_credit-g.arff')
with open(data_path, 'r') as f:
    arff = liac_arff.load(f)
# `arff['data']` is a list of rows, `arff['attributes']` lists columns
```

5. Project-specific guidance for edits
- Prefer small, reversible changes. Since production/test harnesses are absent, keep scope limited to:
  - Notebook edits (clear markdown + code cells) or
  - Adding modules under `source_code/` or `src/` and updating `requirements.txt`.
- When adding Python modules, mirror importable package structure (create `__init__.py` if you add packages in `src/`).
- Do not remove or rename `data/` files unless instructed—these are the canonical dataset.

6. What to look for when asked to implement features
- If task mentions modeling, look in the notebook for preprocessing and model cells — copy patterns instead of inventing new ones.
- Use existing libraries from `requirements.txt` (e.g., scikit-learn pipelines) rather than adding new heavy dependencies without approval.

7. Example prompts the agent should ask the user (when needed)
- "Should new reusable code live under `source_code/` or remain in the notebook?"
- "Can I update `requirements.txt` to add a new dependency?"

8. Files/locations to inspect first
- `notebooks/project2_german_credit.ipynb` — analysis & current code
- `data/dataset_31_credit-g.arff` — raw dataset
- `requirements.txt` — declared dependencies

If anything here is unclear or you want the instructions to emphasize additional workflows (CI, packaging, tests), tell me what to include and I will iterate.

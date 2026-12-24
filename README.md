# AI Programming Foundations Project

## Project Description

This project builds a complete, reproducible data workflow in Python. A single Jupyter notebook, `data_workflow.ipynb`, loads the Wine Quality dataset, cleans it with reusable functions, explores it with summary statistics, and presents three visualizations and a written interpretation. No machine learning model is trained; the workflow is a foundation for later modelling work.

**Dataset:** Wine Quality, UCI Machine Learning Repository: https://archive.ics.uci.edu/dataset/186/wine+quality

The dataset file, `winequality.csv` (6,497 rows, 13 columns), is included in this repository next to the notebook.

## How to Run the Project

You need Python 3.9 or higher and Git.

1. Clone the repository and move into it:

   ```bash
   git clone https://github.com/alokproc/ai-programming-foundations-project.git
   cd ai-programming-foundations-project
   ```

2. (Recommended) Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # on Windows: .venv\Scripts\activate
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Open the notebook:

   ```bash
   jupyter notebook data_workflow.ipynb
   ```

5. In the Jupyter menu choose **Kernel > Restart & Run All**. The notebook runs from top to bottom without any changes and saves the three charts to the `figures/` folder.

## Reproducibility

`requirements.txt` lists the exact package versions used and was created with:

```bash
pip freeze > requirements.txt
```

## Files

| File | Purpose |
|---|---|
| `data_workflow.ipynb` | The complete data workflow |
| `winequality.csv` | The dataset |
| `source_data/` | Original UCI files and the script that combined them |
| `requirements.txt` | Package versions for reproducibility |
| `module_summary.pdf` | Written report with explanations and references |
| `figures/` | Charts saved by the notebook |

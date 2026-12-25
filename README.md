# SECB3203 Lab 10 - Visualization

Student: Yaaswiny Abbiramavally Thinaharan 

## Setup
    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

## Run
    python -m pytest                 # all tests
    ruff check src                   # style check
    python src/make_figures.py       # writes results/*.png

## What is in this repository
- `src/plots.py` : plot_gc_histogram, plot_group_scatter, plot_qc_counts, save_figure (my code)
- `src/make_figures.py` : my script that makes the report figures into `results/`
- `data/` : synthetic qc_records.csv and expression_ml.csv
- `tests/` : visible tests and my own tests (`test_lab10_plots.py`)
- `AI_USE_LOG.md` : my AI prompt log (or nil return)

## Notes
All data are synthetic. After inspecting the generated `results/gc_hist.png` figure, I verified that the GC column was correctly mapped to `gc_percent` and noted that Matplotlib auto-placed decimal y-axis ticks (0.5, 1.5, 2.5) on a small integer count histogram, while confirming that `results/qc_counts.png` starts honestly at 0 and `results/group_scatter.png` clearly separates both conditions with a legend.

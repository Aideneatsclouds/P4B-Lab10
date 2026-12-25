# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: Lab 10
- Student name: Yaaswiny Abbiramavally Thinaharan
- Matric no: A24CS0213
- Group ID: 
- AI level: 1
- Tools cited: <UTM format, e.g. OpenAI (2026). ChatGPT (GPT-5). Retrieved 12 October 2026 from https://chat.openai.com>

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [X] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: 26 December 2026
- Tool: Gemini (Google), accessed 26 December 2026, https://gemini.google.com
- Purpose: explain
- Prompt: Explain and guide me through T1 plot_gc_histogram so that it reuses ax, counts every value, and has proper GC labels and a title.
- Output: Explained how the `_axes(ax)` helper avoids creating extra figures and provided a Matplotlib histogram snippet using `ax.hist(values, bins=10)` with `GC content (%)` x-label, y-label, and title.
- Verified by: Ran `python -m pytest` to confirm the visible histogram test passed and checked the saved `results/gc_hist.png`.
- My change: Kept the function signature and docstring from the starter file and used the `BRAND` colour constant with white bin edges.
- Used in: `src/plots.py` (`plot_gc_histogram`)

## Entry 2

- Date: 26 December 2026
- Tool: Gemini (Google), accessed 26 December 2026, https://gemini.google.com
- Purpose: explain
- Prompt: Explain and guide me through T2 plot_group_scatter so each group gets its own scatter collection, colour, and legend entry.
- Output: Explained how looping over `df.groupby(group)` and passing `label=str(name)` to `ax.scatter()` creates one collection per group and populates `ax.legend()`, with axis labels set to exact column names `x` and `y`.
- Verified by: Ran `python -m pytest` to confirm the visible scatter test passed and visually inspected `results/group_scatter.png`.
- My change: Verified the legend showed both `control` and `treated` conditions and kept exact column names on the axes.
- Used in: `src/plots.py` (`plot_group_scatter`)

## Entry 3

- Date: 26 December 2026
- Tool: Gemini (Google), accessed 26 December 2026, https://gemini.google.com
- Purpose: explain
- Prompt: Explain and guide me through T3 plot_qc_counts so the bar chart stays honest with its y-axis starting at zero.
- Output: Explained why a non-zero baseline exaggerates small differences in bar charts and showed how `ax.set_ylim(bottom=0)` locks the y-axis at zero while preserving dict key order as tick labels.
- Verified by: Ran `python -m pytest` to verify bar heights and `ax.get_ylim()[0] == 0`, and inspected `results/qc_counts.png`.
- My change: Applied the `BRAND` colour constant and confirmed both bars (`Pass` and `Flagged`) start honestly at zero.
- Used in: `src/plots.py` (`plot_qc_counts`)

## Entry 4

- Date: 26 December 2026
- Tool: Gemini (Google), accessed 26 December 2026, https://gemini.google.com
- Purpose: explain
- Prompt: Explain and guide me through T4 save_figure so it creates missing parent folders, saves at the requested dpi, and returns a Path.
- Output: Explained using `Path(path).parent.mkdir(parents=True, exist_ok=True)` before `fig.savefig(out_path, dpi=dpi, bbox_inches="tight")` and returning the `pathlib.Path` object.
- Verified by: Ran `python -m pytest` to pass `test_save_figure_visible` and confirmed all three PNGs were written to `results/`.
- My change: Used the existing `Path` import in `src/plots.py` and kept the `dpi: int = 300` default signature.
- Used in: `src/plots.py` (`save_figure`)

## Entry 5

- Date: 26 December 2026
- Tool: Gemini (Google), accessed 26 December 2026, https://gemini.google.com
- Purpose: debug
- Prompt: Guide me through T5 src/make_figures.py and my own tests in tests/test_lab10_plots.py, and help debug KeyError: 'gc' when running the script.
- Output: Guided me to check the CSV column names with pandas, identified the column as `gc_percent`, fixed an indentation typo on the `plot_gc_histogram` line, and provided a structure for `tests/test_lab10_plots.py` using the `_close_figures` fixture.
- Verified by: Ran `python src/make_figures.py`, `python -m pytest`, and `ruff check src`, and inspected all three generated PNG figures in `results/`.
- My change: Updated `qc_df["gc"]` to `qc_df["gc_percent"]`, fixed the 3-space indentation to 4 spaces, added `# noqa: E402` for Agg backend imports, and kept `results/` untracked on GitHub.
- Used in: `src/make_figures.py` and `tests/test_lab10_plots.py`
<!-- Copy the whole 'Entry' block for each extra interaction: ## Entry 2, ## Entry 3 ... -->

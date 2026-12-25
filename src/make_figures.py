"""Generate the three Lab 10 QC report figures from course data."""

import matplotlib
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from plots import (  # noqa: E402
    plot_gc_histogram,
    plot_group_scatter,
    plot_qc_counts,
    save_figure,
)


def main() -> None:
    qc_df = pd.read_csv("data/qc_records.csv")
    expr_df = pd.read_csv("data/expression_ml.csv")

    # 1. GC distribution of all records
    fig, ax = plt.subplots()
    plot_gc_histogram(qc_df["gc_percent"], ax=ax)
    save_figure(fig, "results/gc_hist.png", dpi=150)
    plt.close(fig)

    # 2. gene_A against gene_B by condition
    fig, ax = plt.subplots()
    plot_group_scatter(expr_df, "gene_A", "gene_B", "condition", ax=ax)
    save_figure(fig, "results/group_scatter.png", dpi=150)
    plt.close(fig)

    # 3. QC counts: pass (length >= 500 and n_count <= 10) vs flagged
    passed_mask = (qc_df["length"] >= 500) & (qc_df["n_count"] <= 10)
    counts = {
        "Pass": int(passed_mask.sum()),
        "Flagged": int((~passed_mask).sum()),
    }

    fig, ax = plt.subplots()
    plot_qc_counts(counts, ax=ax)
    save_figure(fig, "results/qc_counts.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()
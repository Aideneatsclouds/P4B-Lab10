"""Student tests inspecting Axes objects for Lab 10 plotting functions."""

import matplotlib
import pandas as pd
import pytest

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from plots import plot_gc_histogram, plot_group_scatter, plot_qc_counts  # noqa: E402


@pytest.fixture(autouse=True)
def _close_figures():
    yield
    plt.close("all")


def test_gc_histogram_counts_and_labels():
    fig, ax = plt.subplots()
    values = [42.0, 45.5, 48.0, 52.0, 58.5]
    returned = plot_gc_histogram(values, ax=ax)

    assert returned is ax
    assert "GC" in ax.get_xlabel() and "%" in ax.get_xlabel()
    assert ax.get_ylabel() != ""
    assert ax.get_title() != ""
    assert sum(patch.get_height() for patch in ax.patches) == len(values)


def test_group_scatter_legend_and_exact_labels():
    df = pd.DataFrame(
        {
            "gene_A": [1.0, 2.0, 3.0, 4.0],
            "gene_B": [2.5, 3.5, 1.5, 4.5],
            "condition": ["control", "control", "treated", "treated"],
        }
    )
    ax = plot_group_scatter(df, "gene_A", "gene_B", "condition")

    assert ax.get_xlabel() == "gene_A"
    assert ax.get_ylabel() == "gene_B"
    assert len(ax.collections) == 2
    legend_labels = [t.get_text() for t in ax.get_legend().get_texts()]
    assert set(legend_labels) == {"control", "treated"}


def test_qc_counts_zero_baseline_and_order():
    counts = {"Pass": 950, "Warn": 960, "Flagged": 955}
    ax = plot_qc_counts(counts)

    assert ax.get_ylim()[0] == 0
    assert [patch.get_height() for patch in ax.patches] == [950, 960, 955]
    assert [t.get_text() for t in ax.get_xticklabels()] == ["Pass", "Warn", "Flagged"]
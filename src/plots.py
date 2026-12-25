"""Week 11 - honest, reusable figure functions (they accept and return an Axes)."""
from pathlib import Path

import matplotlib.pyplot as plt

BRAND = "#8A0D3C"


def _axes(ax):
    if ax is None:
        _, ax = plt.subplots()
    return ax


def plot_gc_histogram(values, ax=None):
    """Histogram of GC percentage values."""
    ax = _axes(ax)
    ax.hist(values, bins=10, color=BRAND, edgecolor="white")
    ax.set_xlabel("GC content (%)")
    ax.set_ylabel("Number of amplicons")
    ax.set_title("GC Content Distribution")
    return ax

def plot_group_scatter(df, x: str, y: str, group: str, ax=None):
    """Scatter plot of two columns, one colour per group, with a legend."""
    ax = _axes(ax)
    for name, subset in df.groupby(group):
        ax.scatter(subset[x], subset[y], label=str(name))
    ax.set_xlabel(x)
    ax.set_ylabel(y)
    ax.set_title(f"{y} vs {x} by {group}")
    ax.legend()
    return ax

def plot_qc_counts(counts: dict[str, int], ax=None):
    """Bar chart of QC decisions; the y axis starts at zero."""
    ax = _axes(ax)
    labels = list(counts.keys())
    values = list(counts.values())
    ax.bar(labels, values, color=BRAND)
    ax.set_ylim(bottom=0)
    ax.set_ylabel("Number of reads")
    ax.set_title("QC Pass/Flagged Counts")
    return ax


def save_figure(fig, path, dpi: int = 300) -> Path:
    """Save a figure, creating the parent folder, and return the path."""
    out_path = Path(path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=dpi, bbox_inches="tight")
    return out_path

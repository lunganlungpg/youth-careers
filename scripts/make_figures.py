"""Draw all figures: python scripts/make_figures.py. Output: figures/*.svg, *.png."""

from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt

import youthcareers as ys

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures"
BLUE, ORANGE, GREEN = "#257de0", "#e0601f", "#009e7f"
INK, MUTED, GREY = "#191919", "#666666", "#a3a3a3"
mpl.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9, "axes.titlesize": 9.5, "axes.titleweight": "bold",
    "axes.titlelocation": "left", "axes.edgecolor": "#c2c2c2", "axes.labelcolor": INK,
    "text.color": INK, "xtick.color": MUTED, "ytick.color": MUTED, "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": True, "grid.color": "#e7e7e7", "grid.linewidth": 0.7,
    "axes.axisbelow": True, "legend.frameon": False, "legend.fontsize": 8.5, "lines.linewidth": 2,
    "svg.hashsalt": "youth", "figure.constrained_layout.use": True, "savefig.facecolor": "white"})
C = ys.load_claims()
# Samples that are not known exactly or not people
SKIP = ("degree",)


def save(fig, name):
    fig.savefig(OUT / f"{name}.svg", metadata={"Date": None})
    fig.savefig(OUT / f"{name}.png", dpi=300)
    plt.close(fig)
    print(name)


def margins():
    """Shares of people with a known number of answers, with 95% intervals."""
    keys = [k for k, r in C.items() if r["unit"] == "%" and r["n"] and k not in SKIP]
    keys.sort(key=lambda k: (C[k]["n"], C[k]["value"]))
    fig, ax = plt.subplots(figsize=(7.6, 0.9 + 0.3 * len(keys)))
    for i, k in enumerate(keys):
        p, n = C[k]["value"] / 100, C[k]["n"]
        lo, hi = ys.wilson(p, n)
        color = ORANGE if n < 500 else BLUE
        ax.plot([100 * lo, 100 * hi], [i, i], color=color, lw=2.5, solid_capstyle="round")
        ax.plot(100 * p, i, "o", color=color, ms=6, mec="white", mew=1)
        ax.text(103, i, f"{n:,.0f}", va="center", ha="right", fontsize=8, color=MUTED)
    names = [f"{C[k]['metric']} ({C[k]['region']}, {C[k]['group'].split(',')[0]})" for k in keys]
    ax.set_yticks(range(len(keys)), names, color=INK, fontsize=8)
    ax.text(103, len(keys) - 0.4, "answers", ha="right", fontsize=8, color=MUTED)
    ax.set(xlim=(0, 104), ylim=(-0.6, len(keys)), xlabel="Share (%), with 95% interval")
    ax.grid(axis="y", visible=False)
    save(fig, "margins")


def jobs_and_gap():
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.6, 3.2), width_ratios=(1, 1.1))
    made, lost = C["jobs_created"]["value"], C["jobs_displaced"]["value"]
    a.bar(["created", "displaced", "net"], [made, -lost, made - lost], 0.6,
          color=[BLUE, ORANGE, GREY])
    for i, h in enumerate((made, -lost, made - lost)):
        a.text(i, h + (5 if h > 0 else -5), f"{abs(h):.0f}", ha="center",
               va="bottom" if h > 0 else "top", fontsize=8.5)
    a.axhline(0, color=INK, lw=0.8)
    a.set(title="(a) Jobs expected by 2032", ylabel="Million jobs", ylim=(-165, 250))
    a.grid(axis="x", visible=False)
    for (x, y), color, name in (((-11, 10), ORANGE, "falling and rising"),
                                ((-19, 0), BLUE, "falling and flat"),
                                ((0, 23.5), GREEN, "flat and rising")):
        b.plot([y], [x], "o", color=color, ms=8, mec="white", mew=1)
        b.annotate(name, (y, x), (8, -9), textcoords="offset points", fontsize=8.5)
    ys_line = [-5 + 0.5 * i for i in range(73)]
    b.plot(ys_line, [100 * (0.81 * (1 + g / 100) - 1) for g in ys_line], color=GREY, lw=1.5,
           zorder=0)
    b.set(title="(b) Ways to get a gap of 19%", xlabel="Change in other jobs (%)",
          ylabel="Change in exposed jobs (%)", xlim=(-8, 46), ylim=(-26, 9))
    save(fig, "jobs_and_gap")


if __name__ == "__main__":
    margins()
    jobs_and_gap()

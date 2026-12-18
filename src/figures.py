"""Figures of the article, from results/merged.csv and results/normals.csv.

Figure 1: every city and year, white / green / no value (threshold 1 cm,
the merged station series). The four Belarusian regional centres without a
station series (Grodno, Gomel, Mogilev, Vitebsk) are left out.
Figure 2: change in the share of white years between 1961-1990 and
1991-2020 for the cities that can be compared, with the 95% Newcombe
interval of the difference.

Run after analyze.py:  python src/figures.py
Needs matplotlib (made with 3.10.9). Output: paper/figures/*.png
"""
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import ListedColormap  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "results"
OUT = ROOT / "paper" / "figures"

WHITE = "#257de0"   # snow on the ground
GREEN = "#f47230"   # no snow
NONE = "#e6e6e6"    # no value
INK = "#191919"
INK2 = "#666666"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.edgecolor": INK2,
    "axes.labelcolor": INK,
    "xtick.color": INK2,
    "ytick.color": INK,
    "svg.hashsalt": "new-year-snow",
})
META = {"Software": None}


def fig_years():
    rows = [r for r in csv.DictReader((RES / "merged.csv").open(encoding="utf-8"))
            if r["threshold"] == "1"]
    years = sorted({int(r["year"]) for r in rows})
    grid = {}
    for r in rows:
        v = r["white"]
        grid[(r["city"], int(r["year"]))] = 2 if v == "1" else (1 if v == "0" else 0)
    cities = sorted({r["city"] for r in rows})
    cities = [c for c in cities if any(grid[(c, y)] for y in years)]

    def share(c):
        vals = [grid[(c, y)] for y in years if grid[(c, y)]]
        return sum(v == 2 for v in vals) / len(vals)

    cities.sort(key=lambda c: (-share(c), c))
    data = [[grid[(c, y)] for y in years] for c in cities]

    fig, ax = plt.subplots(figsize=(9, 5.2))
    ax.imshow(data, aspect="auto", interpolation="nearest",
              cmap=ListedColormap([NONE, GREEN, WHITE]), vmin=0, vmax=2,
              extent=(years[0] - 0.5, years[-1] + 0.5, len(cities) - 0.5, -0.5))
    for y in range(len(cities) + 1):
        ax.axhline(y - 0.5, color="white", lw=1.5)
    for x in range(years[0], years[-1] + 2):
        ax.axvline(x - 0.5, color="white", lw=0.6)
    ax.set_yticks(range(len(cities)))
    ax.set_yticklabels(["%s  %d%%" % (c, round(100 * share(c))) for c in cities])
    ax.set_xticks([y for y in years if y % 10 == 0])
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_title("Snow on the ground on the morning of 31 December, 1950-2025\n"
                 "(at least 1 cm at the main station; % = share white of known years)",
                 loc="left", fontsize=10, color=INK)
    ax.legend(handles=[Patch(color=WHITE, label="white"),
                       Patch(color=GREEN, label="green (no snow)"),
                       Patch(color=NONE, label="no value")],
              loc="upper left", bbox_to_anchor=(0, -0.06), ncol=3, frameon=False)
    fig.tight_layout()
    fig.savefig(OUT / "fig1-city-years.png", dpi=200, metadata=META)
    plt.close(fig)


def fig_normals():
    rows = [r for r in csv.DictReader((RES / "normals.csv").open(encoding="utf-8"))
            if r["series"] == "stations" and r["threshold"] == "1" and r["difference"]]
    rows.sort(key=lambda r: float(r["difference"]))
    fig, ax = plt.subplots(figsize=(7, 4))
    for i, r in enumerate(rows):
        d = 100 * float(r["difference"])
        lo, hi = 100 * float(r["newcombe_low"]), 100 * float(r["newcombe_high"])
        ax.plot([lo, hi], [i, i], color=WHITE, lw=2, solid_capstyle="round")
        ax.plot([d], [i], "o", ms=7, color=WHITE, mec="white", mew=1.5)
        ax.text(hi + 2, i, "%s/%s → %s/%s" % (
            r["white_1961_1990"], r["known_1961_1990"],
            r["white_1991_2020"], r["known_1991_2020"]),
            va="center", fontsize=8, color=INK2)
    ax.axvline(0, color=INK2, lw=1)
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([r["city"] for r in rows])
    ax.set_xlim(-60, 45)
    ax.set_xlabel("change in share of white years, percentage points "
                  "(dot) with 95% interval (line)")
    ax.grid(axis="x", color="#eeeeee", lw=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.set_title("1991-2020 against 1961-1990: white New Year's Eves per 30 years\n"
                 "(cities with at least 24 known years in each period)",
                 loc="left", fontsize=10, color=INK)
    fig.tight_layout()
    fig.savefig(OUT / "fig2-normals.png", dpi=200, metadata=META)
    plt.close(fig)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    fig_years()
    fig_normals()


if __name__ == "__main__":
    main()

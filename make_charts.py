"""
Task #4: Visualisasi chart dari yc_startups_5000.csv -> charts/*.png
Chart:
  1. industri vs exit-rate (kohort matang <= 2018, n>=30)
  2. survival curve per kohort
  3. distribusi ukuran tim (log)
  4. top 10 negara
"""
import os

import matplotlib

matplotlib.use("Agg")  # non-interactive backend
import matplotlib.pyplot as plt
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(BASE, "yc_startups_5000.csv")
OUT = os.path.join(BASE, "charts")
MATURE_CUTOFF = 2018
COLORS = ["#2E86AB", "#A23B72", "#F18F01", "#C73E1D", "#3B1F2B"]


def load() -> pd.DataFrame:
    df = pd.read_csv(CSV)
    df["team_size"] = pd.to_numeric(df["team_size"], errors="coerce")
    df["outcome"] = df["status"].map(
        {"Acquired": "Exit", "Public": "Exit", "Active": "Survived", "Inactive": "Failed"}
    )
    return df


def chart_industry_exit(df: pd.DataFrame) -> str:
    mature = df[df["batch_year"] <= MATURE_CUTOFF]
    rows = []
    for ind, g in mature.groupby("industry"):
        if len(g) >= 30:
            rows.append({"industry": ind, "exit%": (g["outcome"] == "Exit").mean() * 100,
                         "failed%": (g["outcome"] == "Failed").mean() * 100})
    t = pd.DataFrame(rows).sort_values("exit%", ascending=True)
    fig, ax = plt.subplots(figsize=(9, 5))
    y = range(len(t))
    ax.barh([i - 0.2 for i in y], t["exit%"], height=0.4, color=COLORS[0], label="Exit rate %")
    ax.barh([i + 0.2 for i in y], t["failed%"], height=0.4, color=COLORS[3], label="Failed rate %")
    ax.set_yticks(list(y))
    ax.set_yticklabels(t["industry"])
    ax.set_xlabel("Persen (%)")
    ax.set_title(f"Exit vs Failed rate per industri (kohort <= {MATURE_CUTOFF}, n>=30)")
    ax.legend(loc="lower right")
    for i, (e, f) in enumerate(zip(t["exit%"], t["failed%"])):
        ax.text(e + 0.5, i - 0.2, f"{e:.0f}%", va="center", fontsize=8)
        ax.text(f + 0.5, i + 0.2, f"{f:.0f}%", va="center", fontsize=8)
    ax.grid(axis="x", alpha=0.3)
    fig.tight_layout()
    path = os.path.join(OUT, "1_industry_exit_failed.png")
    fig.savefig(path, dpi=130)
    plt.close(fig)
    return path


def chart_survival(df: pd.DataFrame) -> str:
    labels, surv, exit_, failed = [], [], [], []
    for label, lo, hi in [("2005-2010", 2005, 2010), ("2011-2015", 2011, 2015),
                          ("2016-2020", 2016, 2020), ("2021-2025", 2021, 2025)]:
        g = df[(df["batch_year"] >= lo) & (df["batch_year"] <= hi)]
        labels.append(label)
        surv.append((g["outcome"] == "Survived").mean() * 100)
        exit_.append((g["outcome"] == "Exit").mean() * 100)
        failed.append((g["outcome"] == "Failed").mean() * 100)
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(labels, surv, marker="o", linewidth=2.5, color=COLORS[0], label="Survived")
    ax.plot(labels, exit_, marker="s", linewidth=2.5, color=COLORS[1], label="Exit")
    ax.plot(labels, failed, marker="^", linewidth=2.5, color=COLORS[3], label="Failed")
    for xs, ys in [(labels, surv), (labels, exit_), (labels, failed)]:
        for x, v in zip(xs, ys):
            ax.annotate(f"{v:.0f}%", (x, v), textcoords="offset points",
                        xytext=(0, 8), ha="center", fontsize=8)
    ax.set_ylabel("Persen (%)")
    ax.set_title("Survival curve per kohort batch - makin muda kohort makin banyak yang masih Active")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    path = os.path.join(OUT, "2_survival_curve.png")
    fig.savefig(path, dpi=130)
    plt.close(fig)
    return path


def chart_team_size(df: pd.DataFrame) -> str:
    ts = df["team_size"].dropna()
    ts = ts[ts > 0]
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.hist(ts, bins=60, color=COLORS[4], alpha=0.85)
    ax.set_xscale("log")
    ax.set_xlabel("Ukuran tim (log scale)")
    ax.set_ylabel("Jumlah perusahaan")
    ax.set_title(f"Distribusi ukuran tim (median {ts.median():.0f}, n={len(ts)})")
    ax.axvline(ts.median(), color=COLORS[2], linestyle="--", linewidth=2, label=f"Median {ts.median():.0f}")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    path = os.path.join(OUT, "3_team_size_distribution.png")
    fig.savefig(path, dpi=130)
    plt.close(fig)
    return path


def chart_countries(df: pd.DataFrame) -> str:
    top = df["country"].value_counts().head(10).sort_values()
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.barh(top.index, top.values, color=COLORS[0])
    ax.set_xlabel("Jumlah perusahaan")
    ax.set_title("Top 10 negara asal startup (5000 sampel)")
    for b, v in zip(bars, top.values):
        ax.text(v + 5, b.get_y() + b.get_height() / 2, str(v), va="center", fontsize=9)
    ax.grid(axis="x", alpha=0.3)
    fig.tight_layout()
    path = os.path.join(OUT, "4_top_countries.png")
    fig.savefig(path, dpi=130)
    plt.close(fig)
    return path


def main() -> None:
    os.makedirs(OUT, exist_ok=True)
    df = load()
    for fn in (chart_industry_exit, chart_survival, chart_team_size, chart_countries):
        print("OK", fn(df))


if __name__ == "__main__":
    main()

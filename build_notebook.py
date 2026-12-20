"""
Build analisa_startup.ipynb (valid Jupyter notebook v4) secara programatik.
Jalankan: python3 build_notebook.py
Lalu eksekusi: jupyter nbconvert --to notebook --execute --inplace analisa_startup.ipynb
"""
import json

CELLS = []


def md(source: str) -> None:
    CELLS.append({"cell_type": "markdown", "metadata": {}, "source": source.splitlines(True)})


def code(source: str) -> None:
    CELLS.append({
        "cell_type": "code", "execution_count": None, "metadata": {},
        "outputs": [], "source": source.splitlines(True),
    })


md("""# Analisa Bisnis Startup - 5000 Perusahaan (YC)

Notebook interaktif dari analisa di folder `startup-business-data`.
Sumber: API publik yc-oss (data perusahaan Y Combinator).

Alur: audit data -> eksplorasi -> outcome per kohort/industri -> uji statistik -> risk-reward matrix -> kesimpulan.
""")

code("""import math
import pandas as pd
import matplotlib.pyplot as plt

%matplotlib inline
pd.set_option("display.max_columns", 30)
df = pd.read_csv("yc_startups_5000.csv")
print("Shape:", df.shape)
df.head(3)""")

md("## 1. Audit kualitas data")

code("""df["team_size"] = pd.to_numeric(df["team_size"], errors="coerce")
missing = df.isna().sum()
missing = missing[missing > 0].sort_values(ascending=False)
print("Duplikat nama:", df["name"].duplicated().sum())
print("Kolom dengan missing value:")
print(missing.to_string())
df[["batch_year", "launched_year"]].describe().round(0)""")

md("## 2. Eksplorasi data\n\n### 2a. Industri, status, stage")

code("""print("== Top industri ==")
print(df["industry"].value_counts().to_string())
print("\\n== Status ==")
print((df["status"].value_counts(normalize=True) * 100).round(1).to_string())
print("\\n== Stage ==")
print((df["stage"].value_counts(normalize=True) * 100).round(1).to_string())""")

md("### 2b. Geografi & ukuran tim")

code("""print("== Top 10 negara ==")
print(df["country"].value_counts().head(10).to_string())
print("\\nMedian ukuran tim:", df["team_size"].median())
print("Persen hiring:", round(df["is_hiring"].mean() * 100, 1), "%")""")

code("""fig, axes = plt.subplots(1, 2, figsize=(13, 4))
df["industry"].value_counts().plot.barh(ax=axes[0], color="#2E86AB")
axes[0].set_title("Jumlah startup per industri")
df["batch_year"].value_counts().sort_index().plot(ax=axes[1], color="#A23B72")
axes[1].set_title("Jumlah startup per tahun batch")
axes[1].set_xlabel("Tahun")
plt.tight_layout()
plt.show()""")

md("""## 3. Outcome per kohort & industri

Exit = Acquired/Public, Survived = Active, Failed = Inactive.""")

code("""df["outcome"] = df["status"].map(
    {"Acquired": "Exit", "Public": "Exit", "Active": "Survived", "Inactive": "Failed"}
)
df["cohort"] = pd.cut(
    df["batch_year"], bins=[2004, 2010, 2015, 2020, 2025],
    labels=["2005-2010", "2011-2015", "2016-2020", "2021-2025"],
)
cohort_tbl = (pd.crosstab(df["cohort"], df["outcome"], normalize="index") * 100).round(1)
cohort_tbl["n"] = df.groupby("cohort", observed=True).size()
cohort_tbl""")

code("""fig, ax = plt.subplots(figsize=(9, 4))
for col, marker in [("Survived", "o"), ("Exit", "s"), ("Failed", "^")]:
    ax.plot(cohort_tbl.index.astype(str), cohort_tbl[col], marker=marker, linewidth=2.5, label=col)
ax.set_title("Survival curve per kohort (%)")
ax.set_ylabel("Persen (%)")
ax.legend()
ax.grid(alpha=0.3)
plt.tight_layout()
plt.show()""")

md("""### 3b. Industri vs outcome (kohort matang <= 2018)

Kenapa <= 2018? Kohort muda belum cukup waktu untuk exit/gagal, jadi hasilnya bias.""")

code("""mature = df[df["batch_year"] <= 2018]
ind = (pd.crosstab(mature["industry"], mature["outcome"], normalize="index") * 100).round(1)
ind["n"] = mature.groupby("industry").size()
ind = ind[ind["n"] >= 30].sort_values("Exit", ascending=False)
ind""")

md("""## 4. Uji signifikansi & confidence interval

Karena `scipy` tidak terpasang, chi-square & p-value dihitung manual, dan CI memakai metode Wilson.""")

code("""def gamma_q(a, x):
    \"\"\"Regularized upper incomplete gamma Q(a, x) - untuk p-value chi2.\"\"\"
    if x <= 0:
        return 1.0
    tiny = 1e-300
    b, c, d = x + 1 - a, 1 / tiny, 1 / (x + 1 - a)
    h = d
    for i in range(1, 300):
        an = -i * (i - a)
        b += 2
        d = an * d + b
        d = tiny if abs(d) < tiny else d
        c = b + an / c
        c = tiny if abs(c) < tiny else c
        d = 1 / d
        delta = d * c
        h *= delta
        if abs(delta - 1) < 1e-10:
            break
    return math.exp(-x + a * math.log(x) - math.lgamma(a)) * h


def chi2_pvalue(table):
    obs = table.values.astype(float)
    n = obs.sum()
    exp = obs.sum(axis=1, keepdims=True) @ obs.sum(axis=0, keepdims=True) / n
    mask = exp > 0
    stat = ((obs - exp) ** 2 / exp)[mask].sum()
    dof = (obs.shape[0] - 1) * (obs.shape[1] - 1)
    return stat, dof, gamma_q(dof / 2, stat / 2)


def wilson(k, n, z=1.96):
    p = k / n
    denom = 1 + z * z / n
    center = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return (center - half) * 100, (center + half) * 100


stat, dof, p = chi2_pvalue(pd.crosstab(df["industry"], df["outcome"]))
print(f"Chi-square = {stat:.1f}, dof = {dof}, p-value = {p:.4f}")
print("Signifikan (p<0.05):", p < 0.05)""")

code("""rows = []
for ind_name, g in mature.groupby("industry"):
    n = len(g)
    if n < 30:
        continue
    k = (g["outcome"] == "Exit").sum()
    lo, hi = wilson(k, n)
    rows.append({"industry": ind_name, "n": n, "exit%": round(k / n * 100, 1),
                 "CI_bawah": round(lo, 1), "CI_atas": round(hi, 1)})
ci = pd.DataFrame(rows).sort_values("exit%", ascending=False).set_index("industry")
ci""")

md("""## 5. Risk-reward matrix

- **GOLDEN** = exit tinggi, risiko rendah
- **HIGH-RISK HIGH-REWARD** = exit tinggi tapi failed juga tinggi
- **STABLE** = survive tinggi, tumbuh pelan
- **HINDARI** = failed dominan""")

code("""def classify(ex, fa, su):
    if ex >= 30 and fa < 30:
        return "GOLDEN"
    if ex >= 30:
        return "HIGH-RISK HIGH-REWARD"
    if su >= 45:
        return "STABLE"
    if fa >= 40:
        return "HINDARI"
    return "NETRAL"


rows = []
for ind_name, g in mature.groupby("industry"):
    if len(g) < 30:
        continue
    ex = (g["outcome"] == "Exit").mean() * 100
    fa = (g["outcome"] == "Failed").mean() * 100
    su = (g["outcome"] == "Survived").mean() * 100
    rows.append({"industry": ind_name, "exit%": round(ex, 1), "failed%": round(fa, 1),
                 "survived%": round(su, 1), "posisi": classify(ex, fa, su)})
matrix = pd.DataFrame(rows).sort_values("exit%", ascending=False).set_index("industry")
matrix""")

code("""fig, ax = plt.subplots(figsize=(8, 6))
for pos, grp in matrix.groupby("posisi"):
    ax.scatter(grp["failed%"], grp["exit%"], s=grp["survived%"] * 12, label=pos, alpha=0.8)
    for name, row in grp.iterrows():
        ax.annotate(name, (row["failed%"], row["exit%"]), fontsize=8,
                    textcoords="offset points", xytext=(6, 6))
ax.axhline(30, linestyle="--", color="gray", alpha=0.6)
ax.axvline(30, linestyle="--", color="gray", alpha=0.6)
ax.set_xlabel("Failed rate (%)")
ax.set_ylabel("Exit rate (%)")
ax.set_title("Risk-reward matrix per industri (ukuran titik = survived%)")
ax.legend()
ax.grid(alpha=0.3)
plt.tight_layout()
plt.show()""")

md("""## 6. Kesimpulan keputusan bisnis

1. **Industri berpengaruh signifikan** terhadap outcome (p < 0.05) - bukan kebetulan.
2. **Fintech & Education** termasuk GOLDEN: exit tinggi, failed rendah.
3. **Consumer** paling berisiko (failed ~48%) - hindari model consumer murni tanpa diferensiasi.
4. **Kohort muda belum bisa dinilai** - jangan ambil keputusan dari startup < 5 tahun.
5. **Tim kecil yang tidak tumbuh = red flag** (median tim perusahaan gagal 3 orang).
6. **Analytics & Infrastructure** sub-sektor exit-rate tertinggi - fokus produk data & infra.

**Keterbatasan:** chi-square hanya menguji asosiasi, bukan sebab-akibat; 'Inactive' bukan selalu gagal finansial.""")


def main() -> None:
    notebook = {
        "cells": CELLS,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python", "version": "3.13.1"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    for i, cell in enumerate(notebook["cells"]):
        cell["id"] = f"cell-{i:02d}"
    with open("analisa_startup.ipynb", "w", encoding="utf-8") as f:
        json.dump(notebook, f, indent=1, ensure_ascii=False)
    print(f"Notebook dibuat: analisa_startup.ipynb ({len(CELLS)} cell)")


if __name__ == "__main__":
    main()

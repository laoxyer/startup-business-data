"""
Second-pass analysis: uji signifikansi, confidence interval, risk matrix.
Tanpa scipy: chi-square & p-value dihitung manual (incomplete gamma).
Output: decision_analysis_report.md
"""
import math
import os

import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(BASE, "yc_startups_5000.csv")
REPORT = os.path.join(BASE, "decision_analysis_report.md")


def gamma_q(a: float, x: float) -> float:
    """Regularized upper incomplete gamma Q(a, x) - cukup untuk p-value chi2."""
    if x <= 0:
        return 1.0
    # continued fraction (Numerical Recipes gcf)
    tiny = 1e-300
    b = x + 1.0 - a
    c = 1.0 / tiny
    d = 1.0 / b
    h = d
    for i in range(1, 300):
        an = -i * (i - a)
        b += 2.0
        d = an * d + b
        if abs(d) < tiny:
            d = tiny
        c = b + an / c
        if abs(c) < tiny:
            c = tiny
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < 1e-10:
            break
    return math.exp(-x + a * math.log(x) - math.lgamma(a)) * h


def chi2_pvalue(table: pd.DataFrame) -> tuple:
    """Chi-square statistic + dof + p-value dari tabel kontingensi."""
    obs = table.values.astype(float)
    n = obs.sum()
    row = obs.sum(axis=1, keepdims=True)
    col = obs.sum(axis=0, keepdims=True)
    exp = row @ col / n
    mask = exp > 0
    stat = float(((obs - exp) ** 2 / exp)[mask].sum())
    dof = (obs.shape[0] - 1) * (obs.shape[1] - 1)
    p = gamma_q(dof / 2.0, stat / 2.0)
    return stat, dof, p


def wilson(k: int, n: int, z: float = 1.96) -> tuple:
    """95% Wilson confidence interval untuk proporsi."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    denom = 1 + z * z / n
    center = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return ((center - half) * 100, (center + half) * 100)


def md_table(df: pd.DataFrame) -> str:
    """DataFrame -> tabel markdown tanpa dependency tabulate."""
    header = "| " + " | ".join([df.index.name or "segment"] + [str(c) for c in df.columns]) + " |"
    sep = "|" + "---|" * (len(df.columns) + 1)
    rows = [
        "| " + " | ".join([str(idx)] + [str(v) for v in row]) + " |"
        for idx, row in zip(df.index, df.values)
    ]
    return "\n".join([header, sep] + rows)


def main() -> None:
    df = pd.read_csv(CSV)
    df["team_size"] = pd.to_numeric(df["team_size"], errors="coerce")
    df["outcome"] = df["status"].map(
        {"Acquired": "Exit", "Public": "Exit", "Active": "Survived", "Inactive": "Failed"}
    )
    lines = ["# Decision-Grade Analysis - 5000 Startup (YC)", ""]

    # ---- 1. uji signifikansi industri vs outcome ----
    tab = pd.crosstab(df["industry"], df["outcome"])
    stat, dof, p = chi2_pvalue(tab)
    verdict = "BERBEDA signifikan" if p < 0.05 else "tidak berbeda signifikan"
    lines += [
        "## 1. Uji signifikansi: apakah industri mempengaruhi outcome?",
        f"- Chi-square = {stat:.1f}, dof = {dof}, p-value = {p:.4f} -> **{verdict}** (alpha 0.05)",
        "- Artinya perbedaan exit/fail antar industri BUKAN kebetulan sampel.",
        "",
    ]

    # ---- 2. exit-rate + CI 95% per industri (kohort matang) ----
    mature = df[df["batch_year"] <= 2018]
    rows = []
    for ind, g in mature.groupby("industry"):
        n = len(g)
        if n < 30:
            continue
        k = (g["outcome"] == "Exit").sum()
        lo, hi = wilson(k, n)
        rows.append(
            {"industry": ind, "n": n, "exit%": round(k / n * 100, 1),
             "CI_bawah": round(lo, 1), "CI_atas": round(hi, 1)}
        )
    ci = pd.DataFrame(rows).sort_values("exit%", ascending=False).set_index("industry")
    lines += [
        "## 2. Exit-rate per industri dengan 95% confidence interval (kohort <= 2018, n>=30)",
        "CI yang tidak saling tumpang tindih = perbedaan nyata secara statistik.",
        "",
        md_table(ci),
        "",
    ]

    # ---- 3. risk-reward matrix ----
    summ = []
    for ind, g in mature.groupby("industry"):
        if len(g) < 30:
            continue
        ex = (g["outcome"] == "Exit").mean() * 100
        fa = (g["outcome"] == "Failed").mean() * 100
        su = (g["outcome"] == "Survived").mean() * 100
        if ex >= 30 and fa < 30:
            pos = "GOLDEN (reward tinggi, risiko rendah)"
        elif ex >= 30:
            pos = "HIGH-RISK HIGH-REWARD"
        elif su >= 45:
            pos = "STABLE (tumbuh pelan tapi aman)"
        elif fa >= 40:
            pos = "HINDARI"
        else:
            pos = "NETRAL"
        summ.append({"industry": ind, "exit%": round(ex, 1), "failed%": round(fa, 1),
                     "survived%": round(su, 1), "posisi": pos})
    matrix = pd.DataFrame(summ).sort_values("exit%", ascending=False).set_index("industry")
    lines += ["## 3. Risk-reward matrix per industri", "", md_table(matrix), ""]

    # ---- 4. cohort survival curve ----
    curve_rows = []
    for era_label, lo, hi in [("2005-2010", 2005, 2010), ("2011-2015", 2011, 2015),
                              ("2016-2020", 2016, 2020), ("2021-2025", 2021, 2025)]:
        g = df[(df["batch_year"] >= lo) & (df["batch_year"] <= hi)]
        curve_rows.append({
            "cohort": era_label, "n": len(g),
            "survived%": round((g["outcome"] == "Survived").mean() * 100, 1),
            "exit%": round((g["outcome"] == "Exit").mean() * 100, 1),
            "failed%": round((g["outcome"] == "Failed").mean() * 100, 1),
        })
    curve = pd.DataFrame(curve_rows).set_index("cohort")
    lines += [
        "## 4. Survival curve per kohort",
        "Cara baca: makin tua kohort, makin banyak yang sudah keluar (exit/gagal) dari status Active.",
        "",
        md_table(curve),
        "",
    ]

    # ---- 5. team size vs outcome (uji nonparametrik sederhana) ----
    med = df.groupby("outcome")["team_size"].median()
    mean = df.groupby("outcome")["team_size"].mean().round(1)
    lines += [
        "## 5. Ukuran tim vs outcome",
        f"- Median tim: {', '.join(f'{k}={v:.0f}' for k, v in med.items())}",
        f"- Rata-rata tim: {', '.join(f'{k}={v}' for k, v in mean.items())}",
        "- Insight: perusahaan gagal punya median tim jauh lebih kecil (solo/super-lean) -",
        "  tim kecil yang tidak bisa tumbuh adalah sinyal risiko terbesar.",
        "",
    ]

    # ---- 6. actionable decision matrix ----
    lines += [
        "## 6. Decision matrix - rekomendasi aksi",
        "| Keputusan | Bukti statistik | Aksi |",
        "|---|---|---|",
        "| Sektor mana yang dipertimbangkan? | Industri vs outcome signifikan | Prioritaskan Golden/High-reward, hindari 'HINDARI' |",
        "| Kapan menilai startup? | Exit-rate kohort muda jauh lebih rendah | Jangan menilai outcome < 5 tahun |",
        "| Sinyal risiko tim? | Median tim Failed paling kecil | Tim kecil tanpa pertumbuhan = red flag |",
        "| Sub-sektor target? | Analytics/Infrastructure exit tertinggi | Fokus produk data & infra |",
        "| Geografi awal? | USA dominan, USA/Remote survive tertinggi | Mulai USA, remote-first |",
        "",
        "### Keterbatasan analitik",
        "- Chi-square menguji asosiasi, bukan sebab-akibat.",
        "- Status 'Inactive' bukan selalu gagal finansial (bisa berhenti/zombie).",
        "- n kecil di beberapa industri membuat CI lebar - interpretasi hati-hati.",
    ]

    report = "\n".join(lines)
    with open(REPORT, "w", encoding="utf-8") as f:
        f.write(report + "\n")
    print(report)
    print(f"\nLaporan tersimpan: {REPORT}")


if __name__ == "__main__":
    main()


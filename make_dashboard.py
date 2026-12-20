"""
Task #5: Dashboard HTML self-contained dari yc_startups_5000.csv -> dashboard.html
Chart PNG yang sudah ada di-embed sebagai base64, jadi file bisa dibuka tanpa server.
"""
import base64
import os

import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(BASE, "yc_startups_5000.csv")
CHARTS = os.path.join(BASE, "charts")
OUT = os.path.join(BASE, "dashboard.html")
MATURE_CUTOFF = 2018


def img_b64(path: str) -> str:
    with open(path, "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode()


def kpi_card(label: str, value: str, note: str = "") -> str:
    return (
        f'<div class="kpi"><div class="kpi-value">{value}</div>'
        f'<div class="kpi-label">{label}</div><div class="kpi-note">{note}</div></div>'
    )


def table_html(df: pd.DataFrame, bar_col: str | None = None) -> str:
    head = "".join(f"<th>{c}</th>" for c in [df.index.name or "segment"] + list(df.columns))
    rows = []
    for idx, row in df.iterrows():
        cells = [f"<td class='key'>{idx}</td>"]
        for col, v in zip(df.columns, row):
            if bar_col and col == bar_col:
                w = max(0.0, min(float(v), 100.0))
                cells.append(
                    f"<td><div class='bar-wrap'><div class='bar' style='width:{w}%'></div>"
                    f"<span>{v}</span></div></td>"
                )
            else:
                cells.append(f"<td>{v}</td>")
        rows.append("<tr>" + "".join(cells) + "</tr>")
    return f"<table><thead><tr>{head}</tr></thead><tbody>{''.join(rows)}</tbody></table>"


def main() -> None:
    df = pd.read_csv(CSV)
    df["team_size"] = pd.to_numeric(df["team_size"], errors="coerce")
    df["outcome"] = df["status"].map(
        {"Acquired": "Exit", "Public": "Exit", "Active": "Survived", "Inactive": "Failed"}
    )
    mature = df[df["batch_year"] <= MATURE_CUTOFF]

    # KPI
    kpis = "".join([
        kpi_card("Perusahaan dianalisa", f"{len(df):,}", "sampel 5000 dari 6423"),
        kpi_card("Exit (Acquired/Public)", f"{(df['outcome'] == 'Exit').mean() * 100:.1f}%", f"{int((df['outcome'] == 'Exit').sum())} perusahaan"),
        kpi_card("Masih Active", f"{(df['outcome'] == 'Survived').mean() * 100:.1f}%", ""),
        kpi_card("Failed (Inactive)", f"{(df['outcome'] == 'Failed').mean() * 100:.1f}%", ""),
        kpi_card("Median ukuran tim", f"{df['team_size'].median():.0f} orang", "tim ramping"),
        kpi_card("Sedang hiring", f"{df['is_hiring'].mean() * 100:.1f}%", ""),
        kpi_card("Rentang batch", f"{int(df['batch_year'].min())}-{int(df['batch_year'].max())}", ""),
        kpi_card("Chi-square industri", "p < 0.05", "outcome beda signifikan"),
    ])

    # Tabel industri (mature)
    ind_rows = []
    for name, g in mature.groupby("industry"):
        if len(g) < 30:
            continue
        ex = (g["outcome"] == "Exit").mean() * 100
        fa = (g["outcome"] == "Failed").mean() * 100
        su = (g["outcome"] == "Survived").mean() * 100
        pos = ("GOLDEN" if ex >= 30 and fa < 30 else
               "HIGH-RISK HIGH-REWARD" if ex >= 30 else
               "STABLE" if su >= 45 else
               "HINDARI" if fa >= 40 else "NETRAL")
        ind_rows.append({"industry": name, "n": len(g), "exit%": round(ex, 1),
                         "failed%": round(fa, 1), "survived%": round(su, 1), "posisi": pos})
    ind = pd.DataFrame(ind_rows).sort_values("exit%", ascending=False).set_index("industry")

    # Tabel kohort
    cohort_rows = []
    for label, lo, hi in [("2005-2010", 2005, 2010), ("2011-2015", 2011, 2015),
                          ("2016-2020", 2016, 2020), ("2021-2025", 2021, 2025)]:
        g = df[(df["batch_year"] >= lo) & (df["batch_year"] <= hi)]
        cohort_rows.append({
            "cohort": label, "n": len(g),
            "exit%": round((g["outcome"] == "Exit").mean() * 100, 1),
            "survived%": round((g["outcome"] == "Survived").mean() * 100, 1),
            "failed%": round((g["outcome"] == "Failed").mean() * 100, 1),
        })
    cohort = pd.DataFrame(cohort_rows).set_index("cohort")

    # Tabel negara
    country = df["country"].value_counts().head(10).to_frame("jumlah")
    country.index.name = "country"

    def chart_card(fname: str, title: str) -> str:
        path = os.path.join(CHARTS, fname)
        if not os.path.exists(path):
            return ""
        return (
            f'<div class="chart"><h3>{title}</h3>'
            f'<img src="{img_b64(path)}" alt="{title}"></div>'
        )

    charts = "".join([
        chart_card("1_industry_exit_failed.png", "Exit vs Failed rate per industri"),
        chart_card("2_survival_curve.png", "Survival curve per kohort"),
        chart_card("3_team_size_distribution.png", "Distribusi ukuran tim"),
        chart_card("4_top_countries.png", "Top 10 negara"),
    ])

    html = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Dashboard - 5000 Startup YC</title>
<style>
  :root {{ --bg:#0f172a; --card:#1e293b; --text:#e2e8f0; --muted:#94a3b8; --accent:#38bdf8; }}
  * {{ box-sizing: border-box; }}
  body {{ margin:0; font-family:-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif; background:var(--bg); color:var(--text); padding:24px; }}
  h1 {{ margin:0 0 4px; font-size:26px; }}
  h2 {{ margin:32px 0 12px; font-size:19px; color:var(--accent); border-bottom:1px solid #334155; padding-bottom:6px; }}
  h3 {{ margin:0 0 8px; font-size:14px; color:var(--muted); font-weight:600; }}
  .sub {{ color:var(--muted); font-size:13px; margin-bottom:20px; }}
  .kpis {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(170px,1fr)); gap:12px; }}
  .kpi {{ background:var(--card); border:1px solid #334155; border-radius:10px; padding:14px; }}
  .kpi-value {{ font-size:24px; font-weight:700; color:var(--accent); }}
  .kpi-label {{ font-size:12px; color:var(--text); margin-top:2px; }}
  .kpi-note {{ font-size:11px; color:var(--muted); }}
  table {{ width:100%; border-collapse:collapse; background:var(--card); border-radius:10px; overflow:hidden; font-size:13px; }}
  th, td {{ padding:8px 10px; text-align:left; border-bottom:1px solid #334155; }}
  th {{ background:#273449; color:var(--accent); font-size:12px; text-transform:uppercase; letter-spacing:.04em; }}
  tr:hover td {{ background:#243247; }}
  td.key {{ font-weight:600; }}
  .bar-wrap {{ position:relative; background:#0b1220; border-radius:4px; height:18px; min-width:120px; }}
  .bar {{ height:100%; background:linear-gradient(90deg,#38bdf8,#22d3ee); border-radius:4px; }}
  .bar-wrap span {{ position:absolute; left:6px; top:1px; font-size:11px; }}
  .charts {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(420px,1fr)); gap:16px; }}
  .chart {{ background:var(--card); border:1px solid #334155; border-radius:10px; padding:12px; }}
  .chart img {{ width:100%; border-radius:6px; background:#fff; }}
  footer {{ margin-top:32px; color:var(--muted); font-size:11px; }}
</style>
</head>
<body>
  <h1>Dashboard Analisa Bisnis Startup</h1>
  <div class="sub">5000 perusahaan YC | sumber: yc-oss API publik | dibuat otomatis dari <code>yc_startups_5000.csv</code></div>

  <h2>Key Metrics</h2>
  <div class="kpis">{kpis}</div>

  <h2>Risk-Reward per Industri <span style="font-size:12px;color:var(--muted)">(kohort matang &le; {MATURE_CUTOFF}, n &ge; 30)</span></h2>
  {table_html(ind, bar_col="exit%")}

  <h2>Outcome per Kohort</h2>
  {table_html(cohort)}

  <h2>Top 10 Negara</h2>
  {table_html(country)}

  <h2>Visualisasi</h2>
  <div class="charts">{charts}</div>

  <footer>Dibuat oleh make_dashboard.py | Catatan: chi-square menguji asosiasi, bukan sebab-akibat. 'Inactive' bukan selalu gagal finansial.</footer>
</body>
</html>
"""
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Dashboard tersimpan: {OUT} ({len(html):,} karakter)")


if __name__ == "__main__":
    main()

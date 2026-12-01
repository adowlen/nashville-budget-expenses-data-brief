"""Charts for the Nashville budget expenses brief. Brand palette: charcoal #232323, amber #E8A33D, teal #2A9D8F.
All figures are on absolute expense magnitudes; variance = actual - budgeted (see stats.json)."""
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = __file__.rsplit("/code/", 1)[0]
S = json.load(open(ROOT + "/stats.json"))
CHAR, AMBER, TEAL, GREY = "#232323", "#E8A33D", "#2A9D8F", "#8A8A8A"
plt.rcParams.update({"font.size": 11, "axes.edgecolor": CHAR, "text.color": CHAR,
                     "axes.labelcolor": CHAR, "xtick.color": CHAR, "ytick.color": CHAR})
FOOT = "Source: Metro Budget to Actual Expenses (FY2010-Present), pulled 2026-12-01, 34,050 expense lines. Magnitudes; variance = actual - budgeted. Derived."

def save(fig, name):
    fig.tight_layout(); fig.savefig(ROOT + "/charts/" + name, dpi=160, bbox_inches="tight"); plt.close(fig); print(name)

by = S["by_year"]
years = [int(y) for y in by]
vpct = [by[str(y)]["variance_pct"] for y in years]
fig, ax = plt.subplots(figsize=(10, 4.6))
colors = [TEAL if v >= 0 else AMBER for v in vpct]
ax.bar([str(y) for y in years], vpct, color=colors)
for i, v in enumerate(vpct):
    ax.text(i, v + (0.25 if v >= 0 else -0.7), f"{v:+.2f}%", ha="center", fontsize=8.5)
ax.axhline(0, color=CHAR, lw=0.8)
ax.set_ylim(-13.5, 1.0)
ax.set_ylabel("Total variance, actual vs budgeted (%)")
ax.set_title("Expense variance by fiscal year, FY2010-FY2025 (comparable lines only)", loc="left", fontweight="bold")
fig.text(0.01, 0.01, FOOT, fontsize=7.5, color=GREY)
save(fig, "chart_variance_by_year.png")

fig, ax = plt.subplots(figsize=(10, 4.6))
ax.plot(years, [by[str(y)]["budgeted_usd"] / 1e9 for y in years], marker="o", color=CHAR, label="Budgeted ($B, magnitudes)")
ax.plot(years, [by[str(y)]["actual_usd"] / 1e9 for y in years], marker="s", color=TEAL, label="Actual ($B, magnitudes)")
ax.set_ylabel("Expenses ($ billions)"); ax.legend(frameon=False, loc="upper left")
ax.set_title("Budgeted vs actual expense totals, FY2010-FY2025 (comparable lines only)", loc="left", fontweight="bold")
fig.text(0.01, 0.01, FOOT, fontsize=7.5, color=GREY)
save(fig, "chart_budgeted_vs_actual_totals.png")

fr = S["by_fund_recent_2024_2025"]
items = sorted(fr.items(), key=lambda kv: kv[1]["variance_usd"])
fig, ax = plt.subplots(figsize=(9.5, 5.2))
ax.barh(range(len(items)), [v["variance_usd"] / 1e6 for _, v in items],
        color=[TEAL if v["variance_usd"] >= 0 else AMBER for _, v in items])
ax.set_yticks(range(len(items))); ax.set_yticklabels([k for k, _ in items])
for i, (_, v) in enumerate(items):
    txt = f"{v['variance_pct']:+.2f}% (${v['variance_usd']/1e6:+,.0f}M)"
    if v["variance_usd"] < -100e6:
        ax.text(v["variance_usd"] / 1e6 + 8, i, txt, va="center", ha="left", color="white", fontweight="bold", fontsize=9)
    elif v["variance_usd"] < 0:
        ax.text(v["variance_usd"] / 1e6 - 6, i, txt, va="center", ha="right", fontsize=9)
    else:
        ax.text(v["variance_usd"] / 1e6 + 6, i, txt, va="center", ha="left", fontsize=9)
ax.set_xlim(-330, 60)
ax.axvline(0, color=CHAR, lw=0.8)
ax.set_xlabel("Variance, actual - budgeted, FY2024+FY2025 combined ($ millions)")
ax.set_title("Variance by fund, FY2024-FY2025 combined (comparable lines only)", loc="left", fontweight="bold", fontsize=10.5)
fig.text(0.01, 0.01, FOOT, fontsize=7.5, color=GREY)
save(fig, "chart_variance_by_fund_recent.png")

cu = S["consistent_under_lines"][:5] + S["consistent_over_lines"][:5]
cu = sorted(cu, key=lambda d: d["variance_usd"])
labels = [(d["label"].split(" / ")[1] + " / " + d["label"].split(" / ")[-1])[:30] + f" ({d['comparable_years']}y)" for d in cu]
fig, ax = plt.subplots(figsize=(10, 6.8))
ax.barh(range(len(cu)), [d["variance_usd"] / 1e6 for d in cu], color=[AMBER if d["variance_usd"] < 0 else TEAL for d in cu])
ax.set_yticks(range(len(cu))); ax.set_yticklabels(labels)
for i, d in enumerate(cu):
    txt = f"${d['variance_usd']/1e6:+,.0f}M ({d['variance_pct']:+.1f}%)"
    if d["variance_usd"] < -100e6:
        ax.text(-8, i, txt, va="center", ha="right", color="white", fontweight="bold", fontsize=8.2)
    else:
        ax.text(d["variance_usd"] / 1e6 + (6 if d["variance_usd"] >= 0 else -6), i, txt, va="center",
                ha="left" if d["variance_usd"] >= 0 else "right", fontsize=9)
ax.set_xlim(-400, 170)
ax.axvline(0, color=CHAR, lw=0.8)
ax.set_xlabel("Total variance $ across all comparable years (lines missing the same way in 8+ years)")
ax.set_title("Most consistent missers: same-direction lines, FY2010-FY2025", loc="left", fontweight="bold", fontsize=11)
fig.text(0.01, 0.01, FOOT, fontsize=7.5, color=GREY)
save(fig, "chart_consistent_missers.png")

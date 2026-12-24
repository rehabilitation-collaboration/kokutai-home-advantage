"""Tables and figures of the paper from results/results.json. Usage (from the repository root): python -I v2/report.py"""
import json
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
R = Path(__file__).resolve().parent / "results"; D = json.loads((R / "results.json").read_text()); S = D["sports"]
CUP = {"emperor": "Emperor's Cup (men and women)", "empress": "Empress's Cup (women)"}; TOP = {"1": "First", "3": "Top 3", "8": "Top 8"}
p = lambda v: "%.1f" % (100 * v)
def table(name, head, rows): (R / name).write_text("\n".join("| " + " | ".join(r) + " |" for r in [head, ["---"] * len(head)] + rows) + "\n")
table("table1.md", ["Standing", "Host year, n/N (%)", "Same prefecture, other years, mean (%)", "Difference, percentage points (95% CI)", "Equal chance (%)"],
      [["%s, %s" % (CUP[c], TOP[k]), "%d/%d (%s)" % (r["hosts_in_top_k"], r["n"], p(r["rate"])), p(r["own_rate"]), "%s (%s to %s)" % (p(r["diff"]), p(r["diff_ci"][0]), p(r["diff_ci"][1])), p(r["chance"])] for c in CUP for k, r in D["own"][c].items()])
ci = lambda r, d=1: "%.*f (%.*f to %.*f)" % (d, r["mean"], d, r["ci"][0], d, r["ci"][1])
line = lambda label, r, d=1: [label, ci(r["judged"], d), ci(r["other"], d), ci(r["difference"], d)]
table("table2.md", ["Comparison", "Judged sports", "Other sports", "Difference"], [line("Emperor's Cup, main analysis", S["main"]), line("Team and racket sports counted as judged", S["team_with_judged"]), line("Scores in standard deviations, not points", S["standardised"], 2), line("Empress's Cup", S["empress"])])
table("table3.md", ["Item", "First version or plan", "This version", "When and why"],
      [["Main test", "Difference between types of sport in early drafts. It was not significant, and a comparison with chance replaced it without saying so", "Host years against other years of the same prefecture", "Before. A random draw cannot show whether strong prefectures happened to host"],
       ["Editions", "1951 to 1954 included, 2023 left out without saying so", "1951 to 1954 left out, 2023 included", "Before. The source gives only standings by season for 1951 to 1954"],
       ["Scores by sport", "Two editions", "Five editions", "Before. More were found"],
       ["Comparison between sports", "Regression on both cups, winter sports included", "Host-year gain against the same prefecture in other editions, Emperor's Cup, winter sports left out", "Before. Hosts of winter sports are chosen separately"],
       ["Start of the second period", "1978", "1964", "Before. Earlier work dates the run of host victories from 1964"],
       ["Sports by the number of prefectures that can enter", "Planned", "Left out of the paper", "After. Two sports had been misclassified, and the results changed with the classification (v2/README.md)"],
       ["Hosts in the top three and top eight by period", "Planned", "Left out of the paper", "After. No reason was recorded. The values are in v2/results/results.json"]])
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False})
fig, axes = plt.subplots(2, 1, figsize=(7, 4.4), sharex=True, sharey=True)
for ax, c in zip(axes, CUP):
    for r in D["host_ranks"]:
        k = r[c]; split = 1951 <= r["year"] <= 1954; ax.plot(r["year"], k or 9, "o", ms=4.5, mfc="white" if split else "#1f5a92", mec="#1f5a92")
    for y in (1963.5, 2015.5): ax.axvline(y, color="0.6", lw=0.8, ls="--")
    ax.set_yticks([1, 3, 5, 8, 9], ["1", "3", "5", "8", "Below 8"]); ax.set_title(CUP[c], loc="left", fontsize=9); ax.set_ylabel("Rank of the host")
axes[0].invert_yaxis(); axes[1].set_xlabel("Year"); fig.tight_layout(); fig.savefig(R / "figure1.png", dpi=200); plt.close(fig)
EN = {"福井": "Fukui 2018", "栃木": "Tochigi 2022", "鹿児島": "Kagoshima 2023", "佐賀": "Saga 2024", "滋賀": "Shiga 2025"}
fig, ax = plt.subplots(figsize=(6.2, 2.8))
for i, h in enumerate(S["hosts"]):
    a, b = S["main"]["other"]["each"][i], S["main"]["judged"]["each"][i]; ax.plot([a, b], [i, i], color="0.7", lw=2, zorder=1)
    ax.plot(a, i, "o", color="#8a8a8a", ms=7, label="Other sports" if not i else None); ax.plot(b, i, "o", color="#c0502d", ms=7, label="Judged sports" if not i else None)
ax.set_yticks(range(5), [EN[h] for h in S["hosts"]]); ax.invert_yaxis(); ax.set_xlim(0, 60); ax.set_xlabel("Host-year gain (points per sport)"); ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, 1.2), ncol=2); fig.tight_layout(); fig.savefig(R / "figure2.png", dpi=200)

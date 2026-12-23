"""Host prefectures at the Kokutai: analyses fixed before running. Reads data/ and writes results/.
Usage (from the repository root): python -I -B v2/run.py"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
D = Path(__file__).resolve().parent; SEED, B = 20261223, 10_000
ranks, hosts, scores = (pd.read_csv(D / "data" / f, dtype={"edition": str}) for f in ("ranks.csv", "hosts.csv", "scores.csv"))
SPLIT = [1951, 1952, 1953, 1954]; CUPS = {"tennou": "emperor", "kougou": "empress"}; KS = (1, 3, 8)
OPEN = {"陸上競技", "ウエイトリフティング", "セーリング", "自転車", "レスリング", "相撲", "クレー射撃", "トライアスロン"}
WINTER = {"スキー競技", "スケート競技", "アイスホッケー"}
best = ranks.groupby(["edition", "cup", "pref"])["rank"].min().to_dict()
main = hosts[~hosts.year.isin(SPLIT)].reset_index(drop=True); original = hosts[hosts.edition != "special"].reset_index(drop=True)
out = {"n_editions": len(main), "n_host_prefectures": int(main.host.nunique())}

def top(edition, cup, pref, k): return best.get((edition, cup, pref), 99) <= k
def wilson(x, n):
    c = stats.binomtest(int(x), int(n)).proportion_ci(0.95, method="wilson"); return [c.low, c.high]
def own(h, cup, k, window=10, gap=0):
    """One row per edition: host in top k, and the share of the same prefecture's non-host editions in top k."""
    rows = []
    for e in h.itertuples():
        o = h[(h.year != e.year) & ((h.year - e.year).abs() <= window) & ((h.year - e.year).abs() > gap)]
        o = [x.edition for x in o.itertuples() if e.host not in x.all_hosts.split("|")]
        rows.append((e.year, e.host, float(top(e.edition, cup, e.host, k)), np.mean([top(x, cup, e.host, k) for x in o]), len(o)))
    return pd.DataFrame(rows, columns=["year", "host", "hit", "base", "n_other"])
def summary(d, k):
    diff = d.hit - d.base; g = [x.values for _, x in diff.groupby(d.host)]; s = np.array([x.sum() for x in g]); n = np.array([len(x) for x in g])
    i = np.random.default_rng(SEED).integers(0, len(g), (B, len(g))); ci = np.percentile(s[i].sum(1) / n[i].sum(1), [2.5, 97.5])
    return {"n": len(d), "hosts_in_top_k": int(d.hit.sum()), "rate": d.hit.mean(), "rate_ci": wilson(d.hit.sum(), len(d)), "own_rate": d.base.mean(), "diff": diff.mean(), "diff_ci": ci.tolist(),
            "chance": k / 47, "other_editions_min": int(d.n_other.min()), "other_editions_median": float(d.n_other.median())}
out["own"] = {c: {k: summary(own(main, cup, k), k) for k in KS} for cup, c in CUPS.items()}
out["own_sensitivity"] = {name: {c: {k: summary(own(h, cup, k, **a), k) for k in KS} for cup, c in CUPS.items()} for name, h, a in
    (("all_other_years", main, {"window": 200}), ("drop_3_years_each_side", main, {"gap": 3}), ("original_75_editions", original, {}))}

PERIODS = ((1948, 1963), (1964, 2015), (2016, 2025)); out["periods"] = {}
for cup, c in CUPS.items():
    for a, b in PERIODS:
        h = main[main.year.between(a, b)]; cell = {"n": len(h)}
        for k in KS:
            x = sum(top(e.edition, cup, e.host, k) for e in h.itertuples()); cell[k] = {"x": x, "rate": x / len(h), "ci": wilson(x, len(h))}
        o = own(main, cup, 1); o = o[o.year.between(a, b)]; cell["own_rate_top1"] = o.base.mean(); out["periods"].setdefault(c, {})["%d-%d" % (a, b)] = cell
out["host_ranks"] = [{"year": int(e.year), "host": e.host, **{c: (int(best[(e.edition, cup, e.host)]) if (e.edition, cup, e.host) in best else None) for cup, c in CUPS.items()}} for e in hosts.sort_values("year").itertuples()]

HOST5 = {2018: "福井", 2022: "栃木", 2023: "鹿児島", 2024: "佐賀", 2025: "滋賀"}
def extra(cup, standardise=False):
    """Host-year score minus the mean of the other 46, less the same quantity averaged over the same prefecture's other editions."""
    rows = []; s = scores[(scores.cup == cup) & ~scores.sport.isin(WINTER)]; rel = {}
    prefs = sorted(scores.pref.unique()); assert len(prefs) == 47
    n = s.groupby("year").sport.nunique().to_dict(); assert n == ({y: 37 for y in HOST5} if cup == "tennou" else {**{y: 34 for y in HOST5}, 2024: 33}), n  # boxing was not held in 2024
    for (y, sp), g in s.groupby(["year", "sport"]):
        v = g.set_index("pref").score.reindex(prefs).fillna(0.0)
        if standardise: v = (v - v.mean()) / v.std(ddof=0)
        rel[(y, sp)] = (v - (v.sum() - v) / 46)
    cat = s.drop_duplicates("sport").set_index("sport").category
    for y, h in HOST5.items():
        for sp in sorted({b for a, b in rel if a == y}):
            other = [rel[(o, sp)][h] for o in HOST5 if o != y and (o, sp) in rel]
            if other: rows.append((y, h, sp, cat[sp], rel[(y, sp)][h], np.mean(other), rel[(y, sp)][h] - np.mean(other), sp in OPEN))
    return pd.DataFrame(rows, columns=["year", "host", "sport", "category", "host_year", "other_years", "extra", "open"])
def tmean(v):
    v = np.asarray(v, float); h = stats.t.ppf(0.975, len(v) - 1) * v.std(ddof=1) / np.sqrt(len(v)); return {"mean": v.mean(), "ci": [v.mean() - h, v.mean() + h], "each": v.tolist()}
def split(d, judged):
    j = d.category.isin(judged); a, b = d[j].groupby("year").extra.mean(), d[~j].groupby("year").extra.mean()
    return {"judged": tmean(a), "other": tmean(b), "difference": tmean(a - b)}
m = extra("tennou"); out["sports"] = {"hosts": [HOST5[y] for y in sorted(HOST5)], "n_sports": int(m.sport.nunique()), "all_sports": tmean(m.groupby("year").extra.mean()), "main": split(m, ["subjective"]),
    "by_category": {c: tmean(g.groupby("year").extra.mean()) for c, g in m.groupby("category")},
    "team_with_judged": split(m, ["subjective", "semi_subjective"]), "standardised": split(extra("tennou", True), ["subjective"]), "empress": split(extra("kougou"), ["subjective"]),
    "places_not_reported": {("open" if o else "limited") + "_" + ("judged" if j else "other"): {**tmean(g.groupby("year").extra.mean()), "n_sports": int(g.sport.nunique())} for (o, j), g in m.groupby([m.open, m.category == "subjective"])},
    "places_all_not_reported": {("open" if o else "limited"): tmean(g.groupby("year").extra.mean()) for o, g in m.groupby("open")}}
m.to_csv(D / "results/sport_extra.csv", index=False)
def clean(x):
    if isinstance(x, dict): return {str(k): clean(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)): return [clean(v) for v in x]
    return x.item() if isinstance(x, np.generic) else x
(D / "results/results.json").write_text(json.dumps(clean(out), ensure_ascii=False, indent=1))
f = lambda r: "%.3f [%.3f, %.3f]" % (r["mean"], *r["ci"])
for name, t in [("main", out["own"])] + list(out["own_sensitivity"].items()):
    for c in t:
        for k, r in t[c].items(): print("%-24s %-8s top%d %d/%d rate %.3f own %.3f diff %.3f [%.3f, %.3f] others min %d" % (name, c, k, r["hosts_in_top_k"], r["n"], r["rate"], r["own_rate"], r["diff"], *r["diff_ci"], r["other_editions_min"]))
for c, t in out["periods"].items():
    for p, r in t.items(): print(c, p, r["n"], "own top1 %.3f" % r["own_rate_top1"], {k: "%d %.3f [%.3f, %.3f]" % (r[k]["x"], r[k]["rate"], *r[k]["ci"]) for k in KS})
S = out["sports"]; print("sports", S["n_sports"], "all", f(S["all_sports"]))
for n in ("main", "team_with_judged", "standardised", "empress"): print(n, {k: f(v) for k, v in S[n].items()}, "each", [round(x, 2) for x in S[n]["difference"]["each"]])
print({k: f(v) for k, v in S["by_category"].items()}); print({k: (v["n_sports"], f(v)) for k, v in S["places_not_reported"].items()}); print({k: f(v) for k, v in S["places_all_not_reported"].items()})

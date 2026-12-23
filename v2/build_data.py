"""Build ranks.csv, hosts.csv and scores.csv. Reads the posted inputs and the saved result pages. Computes no result.
The standings and the 2024 and 2025 scores are read with the code and refs/ of the first version. The pages for 2018, 2022 and 2023
are not shared; save them from the addresses in v2/README.md as RAW/fukui2018/*.html, RAW/tochigi2022/*.html and RAW/jspo-sp2023-sogo/raw.
Usage (from the repository root): python -I -B v2/build_data.py RAW"""
import collections, glob, html, re, sys, unicodedata
from pathlib import Path
import pandas as pd
from python_calamine import CalamineWorkbook
BASE = Path(__file__).resolve().parents[1]; SRC = Path(sys.argv[1]); OUT = BASE / "v2/data"
sys.path.insert(0, str(BASE)); sys.dont_write_bytecode = True
from src.data_loader import load_nagano_high_rank, parse_jspo_xls_long_format
from src.definitions import KOKUTAI_HOSTS, PREFECTURE_TO_CODE as CODE
from src.sport_classifier import get_category
TYPOS = {"大坂": "大阪"}
JSPO = {(63, "kougou", 8): "福岡"}  # the source gives 千葉; the association PDF of the 63rd edition gives 福岡 (719 points; 千葉 is ninth)
ranks, hosts, unread = [], [], []
for _, r in load_nagano_high_rank().iterrows():
    ed = "special" if r.is_special else int(r.kai_num)
    if str(r.rank1).startswith("中"): continue
    prefs = ["鹿児島"] if r.is_special else KOKUTAI_HOSTS[ed]["host_prefs"]
    if r.cup == "tennou": hosts.append((ed, r.year, prefs[0], "|".join(prefs)))
    for i in range(1, 9):
        cell = unicodedata.normalize("NFKC", str(r["rank%d" % i] or "")).strip()
        for part in re.split(r"[・･·,、\s]+", JSPO.get((ed, r.cup, i), cell).replace("福島他6県", "福島")):
            p = TYPOS.get(part, part)
            if p in CODE: ranks.append((ed, r.year, r.cup, i, p, cell))
            else: unread.append((ed, r.year, r.cup, i, cell))
pd.DataFrame(ranks, columns=["edition", "year", "cup", "rank", "pref", "cell"]).to_csv(OUT / "ranks.csv", index=False)
pd.DataFrame(hosts, columns=["edition", "year", "host", "all_hosts"]).to_csv(OUT / "hosts.csv", index=False)
print("editions", len(hosts), "| cells without a readable prefecture:", unread)
print("prefecture listed twice in one table:", [(k, n) for k, n in collections.Counter((e, y, c, p) for e, y, c, _, p, _ in ranks).items() if n > 1])
FIX = {"ボート": "ローイング", "アイスホッケー競技": "アイスホッケー", "山岳": "スポーツクライミング"}
def y2023():
    wb = CalamineWorkbook.from_path(str(SRC / "jspo-sp2023-sogo/raw"))
    for sheet, cup in (("天皇杯都道府県順", "tennou"), ("皇后杯都道府県順", "kougou")):
        rows = wb.get_sheet_by_name(sheet).to_python()
        h = next(i for i, r in enumerate(rows) if "都道府県名" in [str(c) for c in r]); head = [str(c).strip() for c in rows[h]]
        for r in rows[h + 1:]:
            p = re.sub(r"\s", "", str(r[1]))
            for j, s in enumerate(head):
                s = FIX.get(s, s)
                if p in CODE and get_category(s) and str(r[j]).strip() not in ("", "-"): yield (2023, cup, p, s, float(r[j]))
def pages(folder, year):
    for f in sorted(glob.glob(str(SRC / folder / "*.html"))):
        t = open(f, encoding="utf-8").read(); s = re.search(r"selected>([^<(（]+)", t).group(1).strip(); s = FIX.get(s, s); cup = None
        x = [y for y in (re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", "", z))) for z in re.split(r"<(?:br|/p|/div|/tr|/td|/th|/h\d)[^>]*>", t)) if y]
        for i, y in enumerate(x):
            if y.startswith("天皇杯(成績順)"): cup = "tennou"
            elif y.startswith("皇后杯(成績順)"): cup = "kougou"
            elif cup and y in CODE and re.fullmatch(r"\d+位", x[i - 1]) and re.fullmatch(r"[\d.]+", x[i + 1]): yield (year, cup, y, s, float(x[i + 1]))
rows = list(pages("fukui2018", 2018)) + list(pages("tochigi2022", 2022)) + list(y2023())
for kai, year in ((78, 2024), (79, 2025)):
    for cup in ("tennou", "kougou"):
        d = parse_jspo_xls_long_format(kai, cup); cols = {c.lower(): c for c in d.columns}
        sc = cols.get("score") or cols.get("points"); pn = cols.get("pref_name") or cols.get("pref"); sp = cols.get("sport") or cols.get("sport_name")
        rows += [(year, cup, a, FIX.get(b, b), float(c)) for a, b, c in zip(d[pn], d[sp], d[sc]) if pd.notna(c) and a in CODE and get_category(FIX.get(b, b))]
s = pd.DataFrame(rows, columns=["year", "cup", "pref", "sport", "score"]).drop_duplicates(["year", "cup", "pref", "sport"])
s["category"] = s.sport.map(get_category); s.to_csv(OUT / "scores.csv", index=False)
print(s.groupby(["year", "cup"]).agg(cells=("score", "size"), sports=("sport", "nunique"), prefs=("pref", "nunique")).to_string())

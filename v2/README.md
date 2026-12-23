# v2: analysis of the replacement version

The first posted version is retracted (see the notice at the top of the repository README). This folder holds the data and
analysis of the version that replaces it. The files outside `v2/` belong to the first version.

## Run

From the repository root, with Python 3.14 and the packages in `v2/requirements.txt`:

```
python -I -B v2/run.py
python -I -B v2/report.py
python -I v2/paper/build.py
```

`run.py` writes `results/results.json` and `results/sport_extra.csv` (one row per host and sport). `report.py` makes the
tables and figures. `paper/build.py` fills the numbers into `paper/template.md` and writes the manuscript and its PDF.
`build_data.py` made the files in `data/`; it needs the saved pages for 2018, 2022 and 2023, which are not shared.

## Data

- `data/ranks.csv`: top eight prefectures by edition and cup. Prefectures sharing a cell share the rank, and one misprinted
  name (大坂) is read as Osaka. `cell` is the text of the source. The eighth cell is empty in six tables, and the seventh of the
  1958 Empress's Cup reads "Fukushima and six others".
- `data/hosts.csv`: host of each edition. `host` is the first prefecture listed by the Japan Sport Association.
- `data/scores.csv`: score by prefecture, sport and cup. Cups are `tennou` (Emperor's) and `kougou` (Empress's).

## Sources (read in July and December 2026)

- Standings: https://www.nagano-sports.or.jp/kokutai/record/high_rank.html
- Hosts, and scores for 2024 and 2025: https://www.japan-sports.or.jp/kokutai/tabid183.html
- Scores for 2023: https://www.japan-sports.or.jp/kokutai/news/tabid882.html?itemid=4868
- Scores for 2022: https://www.pref.tochigi.lg.jp/tochigikokutai2022/kokutai/ (pages performances_discipline_detail_*.html)
- Scores for 2018: https://info.pref.fukui.lg.jp/fukuikokutai2018/5NS18/ (pages performances_discipline_detail_*.html)
- Entry table for 2024: https://www.japan-sports.or.jp/Portals/0/data/kokutai/jg_kitei_100.pdf

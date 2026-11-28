"""把 GitHub 上的台指期 1 分 K（jason43314-crypto/taiwan-futures-1min-ohlc，大台連續月 TXFR1）
合成日盤 15 分 K（08:45 ~ 13:45，一天 20 根），每年輸出一個檔：

  data/YYYY.json   [["2010-01-04 08:45", o, h, l, c], ...]
  data/index.json  {"years": {"2001": 根數, ...}, "last": "YYYY-MM-DD"}

用法：python build_data.py            # 全部年份
      python build_data.py 2025 2026  # 只重建指定年份
"""
import json
import os
import sys
import urllib.request

REPO = "https://raw.githubusercontent.com/jason43314-crypto/taiwan-futures-1min-ohlc/main/data_TXFR1_{}.sql"
FIRST, LAST = 2001, 2026
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def build_year(year):
    buckets = {}  # (date, bucket) -> [o, h, l, c]
    with urllib.request.urlopen(REPO.format(year), timeout=120) as r:
        for raw in r:
            parts = raw.decode("utf-8", "replace").rstrip("\n").split("\t")
            if len(parts) < 6 or parts[1] != "TXFR1":
                continue
            date, hm = parts[0][:10], parts[0][11:16]
            m = int(hm[:2]) * 60 + int(hm[3:5]) - (8 * 60 + 45)
            if m < 0 or m > 300:          # 只要日盤 08:45 ~ 13:45
                continue
            o, h, l, c = (float(x) for x in parts[2:6])
            key = (date, min(m // 15, 19))
            b = buckets.get(key)
            if b is None:
                buckets[key] = [o, h, l, c]
            else:
                b[1] = max(b[1], h); b[2] = min(b[2], l); b[3] = c
    rows = []
    for (date, k) in sorted(buckets):
        mins = 8 * 60 + 45 + k * 15
        o, h, l, c = buckets[(date, k)]
        rows.append([f"{date} {mins // 60:02d}:{mins % 60:02d}", o, h, l, c])
    return rows


def write_index():
    years, last = {}, None
    for fn in sorted(os.listdir(DATA)):
        if fn[:4].isdigit() and fn.endswith(".json"):
            rows = json.load(open(os.path.join(DATA, fn), encoding="utf-8"))
            if rows:
                years[fn[:4]] = len(rows)
                last = rows[-1][0][:10]
    json.dump({"years": years, "last": last}, open(os.path.join(DATA, "index.json"), "w"), ensure_ascii=False)


def main():
    os.makedirs(DATA, exist_ok=True)
    years = [int(y) for y in sys.argv[1:]] or range(FIRST, LAST + 1)
    for y in years:
        rows = build_year(y)
        json.dump(rows, open(os.path.join(DATA, f"{y}.json"), "w"), separators=(",", ":"))
        print(f"{y}: {len(rows)} 根, {rows[0][0] if rows else '-'} ~ {rows[-1][0] if rows else '-'}", flush=True)
    write_index()


if __name__ == "__main__":
    main()

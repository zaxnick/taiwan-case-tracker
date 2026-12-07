"""台灣重大案件與議題追蹤：cases.json → PDF（電腦版、手機版）。
用法：python3 build.py cases.json [輸出資料夾]
cases.json 是唯一資料來源；網頁版讀同一個檔案。"""
import json, sys, os
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_deep

STAGES = ["偵查中", "一審中", "已判未確定", "部分確定", "全案確定", "政策追蹤"]

def make_D(j):
    d = {k: v for k, v in j.items() if k not in ("classify", "party_matrix", "party_note", "updates", "as_of")}
    H, rows = j["classify"]["head"], j["classify"]["rows"]
    order = {s: i for i, s in enumerate(STAGES)}
    rows = sorted(rows, key=lambda r: order.get(r[0], 9))
    n = len(rows)
    sc = Counter(r[0] for r in rows); tc = Counter(r[2] for r in rows)  # 領域
    pages = []
    for i in range(0, n, 5):
        part = rows[i:i + 5]
        pages.append(dict(title=f"分類總表（{i // 5 + 1}）：依程序階段",
                          lead="主分類是程序階段，決定下一步要盯什麼；領域、類型、政治人物、告發人是標籤。" if i == 0 else "「已判未確定」可上訴；「部分確定」只有部分罪名定讞。",
                          cols=[[dict(type="table", title=f"{part[0][0]} → {part[-1][0]}", head=H, rows=part)]]))
    pm = j["party_matrix"]
    pages.append(dict(title="比重：階段與領域", lead=f"計數單位是「項」（一個案件或議題）。樣本是本追蹤挑選的 {n} 項，不是全國統計。", cols=[
        [dict(type="bars", title=f"依程序階段（{n} 項）", items=[(s, f"{sc.get(s,0)} 項", sc.get(s, 0) or 0.0001) for s in STAGES])],
        [dict(type="bars", title=f"依領域（{n} 項）", items=[(t, f"{c} 項", c) for t, c in tc.most_common()])]]))
    pages.append(dict(title="涉及政治人物：黨籍 × 證據層級", lead="黨籍標事件當時身分。被告發不等於涉案，一審有罪不等於確定。", cols=[
        [dict(type="table", title="同一把尺：各黨人物的司法狀態", head=pm["head"], rows=pm["rows"]),
         dict(type="box", text=j["party_note"])]]))
    d["numbers"] = pages + d["numbers"]
    return d

if __name__ == "__main__":
    j = json.load(open(sys.argv[1], encoding="utf-8"))
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "out")
    os.makedirs(out, exist_ok=True)
    gen_deep.render(make_D(j), outdir=out)

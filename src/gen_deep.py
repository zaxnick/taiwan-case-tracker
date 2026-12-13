"""Generic deep-report generator: desktop (A4 landscape) + mobile (phone portrait)."""
import subprocess, os, html as H
from tlsvg import svg as tl_svg, LV

LVN = {"L1": "判決", "L2": "起訴", "L3": "監察院", "L4": "官方說法", "L5": "指控"}
PARTY = {"dpp": ("party dpp", "民進黨"), "kmt": ("party kmt", "國民黨"), "tpp": ("party tpp", "民眾黨"),
         "npp": ("party npp", "時代力量"), "ldpp": ("lean ldpp", "民進黨政府任命"), "lkmt": ("lean lkmt", "國民黨政府任命")}

import re as _re
TA = ['gov.tw', 'taipower.com.tw', 'ustr.gov', 'who.int', '165dashboard.tw', 'wikisource.org']
TD = ['pixnet.net', 'blog.udn.com', 'jcshieh.tw', 'thethemeshop.xyz', 'neww.tw', 'zh.wikipedia.org']
TC = ['taiwantt.org.tw', 'today.line.me', 'tw.news.yahoo.com', 'n.yam.com', 'pchome.com.tw', 'tw.stock.yahoo.com', 'taronews.tw', 'fountmedia.io',
      'lifenews.com.tw', 'blocktempo.com', 'techritual.com', 'battway.com.tw', 'newswire.com.tw', 'more-news.tw', 'tdns.net.tw', 'rootlaw.com.tw',
      'uanalyze.com.tw', 'foodchina.com.tw', 'u-car.com.tw', 'globalsecurity.org', 'sigma.world', 'eventsinfocus.org', 'lark.irent.com.tw',
      'cardu.com.tw', 'epochtimes.com', 'epochtimes.com.tw']
def src_tier(s):
    m = _re.search(r'https?://([^/\s]+)', s)
    h = m.group(1).lower().replace('www.', '').split(':')[0] if m else ''
    for t, L in (('D', TD), ('A', TA), ('C', TC)):
        if any(h == d or h.endswith('.' + d) or h.endswith(d) for d in L): return t
    return 'B'
TIERS = []
def _sup(g):
    nums = [int(n) for n in _re.findall(r'\d+', g)]
    off = any(0 < n <= len(TIERS) and TIERS[n - 1] == 'A' for n in nums)
    return f'<sup class="sr{" off" if off else ""}">{g}</sup>'
SECT = (("A", "官方文件（判決、法規、政府統計與公文）"), ("B", "媒體報導"), ("CD", "其他（轉載、小型媒體、部落格等）"))
def src_groups(SR):
    return [(t, [(i + 1, x) for i, x in enumerate(SR) if src_tier(x) in k]) for k, t in SECT]
def T(s, mobile=False):
    s = _re.sub(r"〔([0-9,，–\- ]+)〕", lambda m: _sup(m.group(1)), s)
    for k, (c, n) in PARTY.items():
        if c.startswith("party"):
            tag = f'<span class="{c}">{n}</span>' if mobile else f'<span class="{c}"><i></i>{n}</span>'
        else:
            tag = (f'<span class="lean{" lk" if k == "lkmt" else ""}">{n}</span>' if mobile else f'<span class="{c}">{n}</span>')
        s = s.replace("{" + k + "}", tag)
    for k, n in LVN.items():
        s = s.replace("[" + k + "]", f'<span class="lvl {k}">{n}</span>')
    return s

def L(k): return f'<span class="lvl {k}">{LVN[k]}</span>'

LEGEND_D = ('<p class="small">' + "".join(L(k) for k in LVN) +
            ' 判決＝法院判決；起訴＝檢方指控（未判決前推定無罪）；監察院＝行政責任認定；官方說法；指控＝未經調查認定。</p>'
            '<div class="legend small">政黨標示：' + T("{dpp} {kmt} {tpp} {npp} {ldpp} {lkmt}") +
            '｜實心＝黨員或代表該黨參選；虛線＝無黨籍（或黨籍未查到），曾受該黨政府任命為政務官；只表示任命關係，不代表個人政治立場。常任文官與業者不標。色塊代替正式黨徽。</div>')

def page(d, title, lead, body, n):
    return (f'<div class="page"><div class="bar"></div><div class="crumb">{d["name"]}｜電腦版</div>'
            f'<h1>{title}</h1><div class="lead">{lead}</div>{body}'
            f'<div class="foot"><span>{d["name"]}｜電腦版｜資料截至 {d.get("as_of", "2026-12-07")}</span><b>{n:02d}</b></div></div>')

def bars_d(g):
    mx = max(v for _, _, v in g["items"])
    o = f'<h3>{g["title"]}</h3><div class="bars">'
    for lab, vs, v in g["items"]:
        o += (f'<div class="brow"><span>{lab}</span><div class="btrack"><div class="bfill" style="width:{v/mx*100:.1f}%"></div></div>'
              f'<span class="bval">{vs}</span></div>')
    o += "</div>"
    if g.get("note"): o += f'<p class="small">{T(g["note"])}</p>'
    return o

VD = {"相符": "v1", "部分相符": "v2", "有落差": "v3", "無法查證": "v4"}
COLS = ["#257de0", "#f47230", "#00b894"]
def stack_d(s):
    tot = sum(v for _, v in s["items"])
    o = f'<h3>{T(s["title"])}</h3><div class="stack">' + "".join(
        f'<div style="width:{v/tot*100:.1f}%;background:{COLS[i]}"></div>' for i, (_, v) in enumerate(s["items"])) + "</div>"
    o += '<div class="key">' + "".join(f'<span><i style="background:{COLS[i]}"></i>{lab}</span>' for i, (lab, _) in enumerate(s["items"])) + "</div>"
    if s.get("note"): o += f'<p class="small">{T(s["note"])}</p>'
    return o

def desktop(d):
    P = []
    # 1 cover
    tiles = "".join(f'<div class="tile"><div class="n">{a}</div><div class="l">{T(b)}</div></div>' for a, b in d["kpis"])
    concl = "".join(f'<p><b>{a}：</b>{T(b)}</p>' for a, b in d["conclusion"])
    P.append(("{name}（電腦版）".format(**d), d["subtitle"],
              f'<div class="tiles">{tiles}</div><h3>重點結論</h3>{concl}<h3>標示說明</h3>{LEGEND_D}'))
    # 2 background
    left = "".join(f'<h3>{a}</h3><p>{T(b)}</p>' for a, b in d["bg_left"])
    right = "".join(f'<div class="box" style="margin-bottom:8px"><b>{T(a)}</b><ul>' + "".join(f"<li>{T(x)}</li>" for x in xs) + "</ul></div>"
                    for a, xs in d["bg_right"])
    P.append(("背景與制度", d.get("bg_lead", "先看政策怎麼設計，才能判斷哪裡出問題。"), f'<div class="two"><div>{left}</div><div>{right}</div></div>'))
    # timelines
    for t in d["timelines"]:
        s = tl_svg(t["start"], t["end"], t["lanes"], t["events"], t.get("spans", []), today=t.get("today"))
        P.append((t["title"], t["lead"], s + '<div class="small" style="margin-top:4px">點的顏色＝證據層級：' + "".join(L(k) for k in LVN) +
                  '｜橫條＝持續期間｜政黨色塊標示發言者或事件主角所屬政黨。</div>' +
                  (f'<div class="box" style="margin-top:8px">{T(t["note"])}</div>' if t.get("note") else "")))
    # numbers pages
    for npg in d["numbers"]:
        cols = []
        for col in npg["cols"]:
            c = ""
            for blk in col:
                if blk["type"] == "bars": c += bars_d(blk)
                elif blk["type"] == "stack": c += stack_d(blk)
                elif blk["type"] == "box": c += f'<div class="box" style="margin-top:6px">{T(blk["text"])}</div>'
                elif blk["type"] == "table":
                    c += f'<h3>{blk["title"]}</h3><table><tr>' + "".join(f"<th>{h}</th>" for h in blk["head"]) + "</tr>" + "".join(
                        "<tr>" + "".join(f"<td>{T(x)}</td>" for x in r) + "</tr>" for r in blk["rows"]) + "</table>"
            cols.append(c)
        body = f'<div class="two">' + "".join(f"<div>{c}</div>" for c in cols) + "</div>" if len(cols) > 1 else cols[0]
        P.append((npg["title"], npg["lead"], body))
    # case tracker
    if d.get("cases"):
        C = d["cases"]
        for i in range(0, len(C), 2):
            cards = ""
            for c in C[i:i+2]:
                rows = "".join(f'<tr><td style="width:24%;color:#5a6670">{k}</td><td>{T(v)}</td></tr>' for k, v in c["rows"])
                cards += f'<div><div class="box" style="padding:6px 8px"><b>{T(c["title"])}</b> <span class="vd {VD[c["v"]]}">{c["v"]}</span><table style="margin-top:4px">{rows}</table></div></div>'
            P.append((f'案件追蹤（{i//2+1}）', "每案固定欄位：時間、偵查時長、罪名變化、確定與否、人身狀態、沒收返還、說法與實際。", f'<div class="two">{cards}</div>'))
    # reality check
    if d.get("reality"):
        R = d["reality"]
        for i in range(0, len(R), 4):
            rows = "".join(f'<tr><td><b>{T(t)}</b></td><td>{T(o)}</td><td>{T(a)}</td><td><span class="vd {VD[v]}">{v}</span><div class="small" style="margin-top:3px">{T(n)}</div></td></tr>' for t, o, a, v, n in R[i:i+4])
            P.append(("官方說法與實際查核" + (f'（{"一二三四"[i//4]}）' if len(R) > 4 else ""), "官方說法不等於事實；每列對照獨立資料、司法文件或其他單位的數字。",
                      f'<table class="cmp"><tr><th style="width:15%">項目</th><th style="width:25%">官方或當事方說法</th><th>實際資料與出入</th><th style="width:19%">判斷</th></tr>{rows}</table>'
                      + ('<p class="small" style="margin-top:6px">判斷：' + "".join(f'<span class="vd {c}">{k}</span>' for k, c in VD.items()) + ' 「無法查證」表示目前沒有獨立資料可以驗證，不代表說法錯誤。</p>' if i == 0 else "")))
    # people
    for i in range(0, len(d["people"]), 13):
        chunk = d["people"][i:i+13]
        rows = "".join(f'<tr><td>{a}</td><td>{b}</td><td>{T(c) if c else "未推定"}</td><td>{T(r)}</td><td><b>{T(e)}</b></td></tr>' for a, b, c, r, e in chunk)
        P.append(("人物、角色與結果", "角色依官方文件與主要報導；黨派依前述規則。",
                  f'<table><tr><th style="width:13%">人物</th><th style="width:20%">當時職務</th><th style="width:11%">黨派</th><th>在本議題的角色</th><th style="width:22%">司法結果與目前去向</th></tr>{rows}</table>'
                  + (f'<p class="small" style="margin-top:6px">{T(d["people_note"])}</p>' if d.get("people_note") and i + 13 >= len(d["people"]) else "")))
    # issues
    n_is = len(d["issues"]); per = max(1, n_is if n_is <= 5 else -(-n_is // 2))
    for i in range(0, n_is, per):
        chunk = d["issues"][i:i+per]
        rows = "".join(f'<tr><td><b>{t}</b></td><td>{T(a)}</td><td>{T(b)}</td><td>{T(c)}</td><td class="st">{s}</td></tr>' for t, a, b, c, s in chunk)
        P.append(("爭點對照" if per == n_is else f'爭點對照（{"一二三四"[i//per]}）', "每列：誰指控、怎麼回應、調查或官方認定、目前狀態。",
                  f'<table class="cmp"><tr><th style="width:14%">爭點</th><th style="width:23%">指控／質疑</th><th style="width:23%">回應</th><th>認定</th><th style="width:10%">狀態</th></tr>{rows}</table>'))
    # positions
    cards = "".join(f'<div class="card"><b class="t">{a}</b>' + "<br>".join(T(x) for x in xs) + "</div>" for a, xs in d["positions"])
    if d["positions"]: P.append(("各方立場", "並列各方代表性說法，不代表本文立場。", f'<div class="grid g2">{cards}</div>'))
    # open + notes
    op = "<ol>" + "".join(f"<li>{T(x)}</li>" for x in d["open"]) + "</ol>"
    nt = "<ul>" + "".join(f"<li>{T(x)}</li>" for x in d["notes"]) + "</ul>"
    P.append(("仍待釐清與判讀提醒", "查無資料不等於查無關係；未判決者推定無罪。", f'<div class="two"><div><h3>仍待釐清</h3>{op}</div><div><h3>判讀提醒</h3>{nt}</div></div>'))
    # sources
    SR = d["sources"]
    flat = [(t, n, x) for t, items in src_groups(SR) for n, x in items]
    SP = d.get("src_per_page", 40)
    for i in range(0, len(flat), SP):
        chunk = flat[i:i+SP]; html = ""; cur = None
        for t, n, x in chunk:
            if t != cur:
                html += ("</ol>" if cur else "") + f'<h3 class="srch">{t}</h3><ol class="src">'; cur = t
            html += f'<li value="{n}">{x}</li>'
        html += "</ol>"
        P.append(("來源" + (f"（{i//SP+1}）" if len(flat) > SP else ""), "上標數字對應這裡的編號；深底色的數字表示引用官方文件。", html))
    body = "".join(page(d, t, l, b, i + 1) for i, (t, l, b) in enumerate(P))
    return (f'<!DOCTYPE html><html lang="zh-Hant"><head><meta charset="utf-8"><title>{d["name"]}（電腦版）</title>'
            f'<link rel="stylesheet" href="common.css"><link rel="stylesheet" href="deep.css"></head><body>{body}</body></html>')

# ---------------- mobile ----------------
def mobile(d):
    M = lambda s: T(s, True)
    o = [f'<h2 class="first">{d["name"]}｜手機版</h2><h1>{d["name"]}（手機版）</h1><div class="sub">{d["subtitle"]}｜資料截至 {d.get("as_of", "2026-12-07")}</div>']
    o += [f'<div class="kpi"><b>{a}</b><span>{b}</span></div>' for a, b in d["kpis"]]
    o.append("<h2>重點結論</h2>" + "".join(f'<div class="box"><b>{a}：</b>{M(b)}</div>' for a, b in d["conclusion"]))
    o.append('<h3>標示說明</h3><p class="small">證據層級：' + "".join(L(k) for k in LVN) + " 起訴未判決前推定無罪；指控未經調查認定。</p>"
             '<p class="small">政黨：' + M("{dpp} {kmt} {tpp} {npp} {ldpp}") + ' 實心＝黨員或代表參選；虛線＝無黨籍，曾受該黨政府任命為政務官，不代表個人立場。色塊代替正式黨徽。</p>')
    o.append("<h2>背景與制度</h2>" + "".join(f'<h3>{a}</h3><p>{M(b)}</p>' for a, b in d["bg_left"]) +
             "".join(f'<div class="box"><b>{M(a)}</b><ul>' + "".join(f"<li>{M(x)}</li>" for x in xs) + "</ul></div>" for a, xs in d["bg_right"]))
    # vertical timeline: merge all events, group by year
    evs = []
    for t in d["timelines"]:
        for e in t["events"]:
            evs.append(e)
    evs.sort(key=lambda e: e[0])
    o.append('<h2>時間軸</h2><p class="small">點的顏色＝證據層級；方框＝屬於哪一條線。</p>')
    yr = None
    for e in evs:
        y = e[0][:4]
        if y != yr:
            if yr: o.append("</div>")
            o.append(f'<div class="yr">{y}</div><div class="tl">'); yr = y
        txt = e[2]
        if len(e) > 4 and e[4]: txt = "{" + e[4] + "} " + txt
        o.append(f'<div class="ev" style="--c:{LV[e[3]]}"><span class="ln">{e[1]}</span> {L(e[3])}<div class="tx">{M(txt)}</div></div>')
    o.append("</div>")
    # numbers
    for npg in d["numbers"]:
        o.append(f'<h2>{npg["title"]}</h2>')
        for col in npg["cols"]:
            for blk in col:
                if blk["type"] == "bars":
                    mx = max(v for _, _, v in blk["items"])
                    o.append(f'<h3>{blk["title"]}</h3>' + "".join(
                        f'<div class="bar"><div class="t"><span>{lab}</span><b>{vs}</b></div><div class="tr"><div class="f" style="width:{v/mx*100:.1f}%"></div></div></div>'
                        for lab, vs, v in blk["items"]))
                    if blk.get("note"): o.append(f'<p class="small">{M(blk["note"])}</p>')
                elif blk["type"] == "stack":
                    tot = sum(v for _, v in blk["items"])
                    o.append(f'<h3>{M(blk["title"])}</h3><div class="stack">' + "".join(
                        f'<div style="width:{v/tot*100:.1f}%;background:{COLS[i]}"></div>' for i, (_, v) in enumerate(blk["items"])) + "</div>"
                        + '<div class="key">' + "".join(f'<div><i style="background:{COLS[i]}"></i>{lab}</div>' for i, (lab, _) in enumerate(blk["items"])) + "</div>")
                    if blk.get("note"): o.append(f'<p class="small">{M(blk["note"])}</p>')
                elif blk["type"] == "box":
                    o.append(f'<div class="box">{M(blk["text"])}</div>')
                elif blk["type"] == "table":
                    o.append(f'<h3>{blk["title"]}</h3>' + "".join(
                        '<div class="card">' + "".join(f'<div class="r"><span class="k">{h}：</span>{M(x)}</div>' for h, x in zip(blk["head"], r)) + "</div>"
                        for r in blk["rows"]))
    if d.get("cases"):
        o.append('<h2>案件追蹤</h2>' + "".join(
            f'<div class="card"><div class="h">{M(c["title"])} <span class="vd {VD[c["v"]]}">{c["v"]}</span></div>' + "".join(f'<div class="r"><span class="k">{k}：</span>{M(v)}</div>' for k, v in c["rows"]) + "</div>" for c in d["cases"]))
    if d.get("reality"):
        o.append('<h2>官方說法與實際查核</h2><p class="small">判斷：' + "".join(f'<span class="vd {c}">{k}</span> ' for k, c in VD.items()) + '「無法查證」不代表說法錯誤。</p>' + "".join(
            f'<div class="card"><div class="h">{M(t)}</div><div class="r"><span class="k">說法：</span>{M(o_)}</div><div class="r"><span class="k">實際：</span>{M(a)}</div>'
            f'<div class="r"><span class="vd {VD[v]}">{v}</span> {M(n)}</div></div>' for t, o_, a, v, n in d["reality"]))
    o.append("<h2>人物與結果</h2>" + "".join(
        f'<div class="card"><div class="h">{a} {M(c) if c else ""}</div><div class="r"><span class="k">職務：</span>{b}</div>'
        f'<div class="r"><span class="k">角色：</span>{M(r)}</div><div class="r"><span class="k">結果與去向：</span><b>{M(e)}</b></div></div>'
        for a, b, c, r, e in d["people"]))
    if d.get("people_note"): o.append(f'<div class="box">{M(d["people_note"])}</div>')
    o.append('<h2>爭點對照</h2><p class="small">每張卡片：指控 → 回應 → 認定 → 狀態。</p>' + "".join(
        f'<div class="card"><div class="h">{t}</div><div class="r"><span class="k">指控：</span>{M(a)}</div><div class="r"><span class="k">回應：</span>{M(b)}</div>'
        f'<div class="r"><span class="k">認定：</span>{M(c)}</div><div class="r"><span class="k">狀態：</span><b>{s}</b></div></div>' for t, a, b, c, s in d["issues"]))
    o.append("<h2>各方立場</h2>" + "".join(f'<div class="card"><div class="h">{a}</div>' + "".join(f'<div class="r">{M(x)}</div>' for x in xs) + "</div>" for a, xs in d["positions"]))
    o.append("<h2>仍待釐清</h2><ol>" + "".join(f"<li>{M(x)}</li>" for x in d["open"]) + "</ol><h3>判讀提醒</h3><ul>" + "".join(f"<li>{M(x)}</li>" for x in d["notes"]) + "</ul>")
    o.append('<h2>來源</h2><p class="small">深底色的上標數字表示引用官方文件。</p>' + "".join(f'<h3>{t}</h3><ol class="src">' + "".join(f'<li value="{n}">{x}</li>' for n, x in items) + "</ol>" for t, items in src_groups(d["sources"]) if items))
    return (f'<!DOCTYPE html><html lang="zh-Hant"><head><meta charset="utf-8"><title>{d["name"]}（手機版）</title>'
            f'<link rel="stylesheet" href="m.css"><style>.lean.lk{{border-color:#1f3a93;color:#1f3a93}}</style></head><body>{"".join(o)}</body></html>')

def render(d, outdir="/home/claude/egg/out"):
    global TIERS
    TIERS = [src_tier(x) for x in d["sources"]]
    os.makedirs(outdir, exist_ok=True)
    base = os.path.dirname(os.path.abspath(__file__))
    for kind, fn in (("電腦版", desktop), ("手機版", mobile)):
        hp = f"{base}/_{d['slug']}_{kind}.html"
        open(hp, "w").write(fn(d))
        pdf = f"{outdir}/{d['name']}_{kind}.pdf"
        subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={pdf}", hp], stderr=subprocess.DEVNULL)
        print(pdf)

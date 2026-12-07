import datetime as dt, html

LV = {"L1": "#1c2b36", "L2": "#b86414", "L3": "#1a6e6a", "L4": "#6b7780", "L5": "#a7b0b6"}
PARTY = {"kmt": ("國民黨", "#1f3a93"), "tpp": ("民眾黨", "#14a3a8"), "dpp": ("民進黨", "#1b9431")}
W, LEFT, RIGHT = 1000, 118, 12
FS = 11

def d(s):
    p = [int(x) for x in s.split("-")] + [1, 1]
    return dt.date(p[0], p[1], p[2])

def tw(s):  # rough text width
    return sum(FS * (0.56 if ord(c) < 128 else 1.0) for c in s)

def svg(start, end, lanes, events, spans, title_marks=(), today=None):
    t0, t1 = d(start), d(end)
    X = lambda s: LEFT + (d(s) - t0).days / (t1 - t0).days * (W - LEFT - RIGHT)
    out, y = [], 30
    # month grid
    ticks = []
    cur = dt.date(t0.year, t0.month, 1)
    while cur <= t1:
        ticks.append(cur)
        cur = dt.date(cur.year + (cur.month == 12), cur.month % 12 + 1, 1)
    lane_y = {}
    # layout labels per lane
    rows_needed = {}
    placed = []
    for ln in lanes:
        evs = sorted([e for e in events if e[1] == ln], key=lambda e: d(e[0]))
        rows = []  # each row: last right edge
        for e in evs:
            x = X(e[0])
            label = e[2]
            pw = 0
            if len(e) > 4 and e[4]:
                pw = tw(PARTY[e[4]][0]) * 0.85 + 12
            w = tw(label) + pw + 14
            lx = x - 4 if x + w < W - RIGHT else x - w + 4
            for i, r in enumerate(rows):
                if lx > r + 6:
                    rows[i] = lx + w; ri = i; break
            else:
                rows.append(lx + w); ri = len(rows) - 1
            placed.append((ln, ri, x, lx, w, e))
        rows_needed[ln] = max(1, len(rows))
    RH = 22
    top = 34
    for ln in lanes:
        h = 26 + rows_needed[ln] * RH + 8
        lane_y[ln] = (top, h)
        top += h + 6
    H = top + 6
    out.append(f'<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans CJK TC" font-size="{FS}">')
    # year/month axis
    for tk in ticks:
        x = LEFT + (tk - t0).days / (t1 - t0).days * (W - LEFT - RIGHT)
        major = tk.month == 1
        out.append(f'<line x1="{x:.1f}" y1="26" x2="{x:.1f}" y2="{H-4}" stroke="{"#9aa6ae" if major else "#e6eaed"}" stroke-width="{1.2 if major else 0.8}"/>')
        if major and x < W - 40:
            out.append(f'<text x="{x+3:.1f}" y="13" font-weight="800" font-size="12" fill="#1c2b36">{tk.year}</text>')
        out.append(f'<text x="{x+2:.1f}" y="25" font-size="8" fill="#6b7780">{tk.month}月</text>')
    # lanes
    for ln in lanes:
        ty, h = lane_y[ln]
        out.append(f'<rect x="0" y="{ty}" width="{W}" height="{h}" fill="#f6f8f9" rx="5" opacity="0.75"/>')
        out.append(f'<text x="8" y="{ty+h/2+4}" font-weight="800" font-size="11" fill="#1a6e6a">{ln}</text>')
        base = ty + 14
        out.append(f'<line x1="{LEFT}" y1="{base}" x2="{W-RIGHT}" y2="{base}" stroke="#1c2b36" stroke-width="1.3"/>')
    # spans
    for s in spans:
        a, b, ln, lab, lv = s
        ty, h = lane_y[ln]; base = ty + 14
        xa, xb = X(a), X(b)
        out.append(f'<rect x="{xa:.1f}" y="{base-4}" width="{xb-xa:.1f}" height="8" rx="4" fill="{LV[lv]}" opacity="0.35"/>')
        if lab:
            out.append(f'<text x="{xa+2:.1f}" y="{base-7}" font-size="8.5" font-weight="700" fill="{LV[lv]}">{lab}</text>')
    # events: stems first, then dots, then labels on top
    for ln, ri, x, lx, w, e in placed:
        ty, h = lane_y[ln]; base = ty + 14
        ly = base + 16 + ri * RH
        out.append(f'<line x1="{x:.1f}" y1="{base}" x2="{x:.1f}" y2="{ly-7}" stroke="{LV[e[3]]}" stroke-width="1" stroke-dasharray="2 2"/>')
    for ln, ri, x, lx, w, e in placed:
        ty, h = lane_y[ln]; base = ty + 14
        out.append(f'<circle cx="{x:.1f}" cy="{base}" r="5" fill="{LV[e[3]]}" stroke="#fff" stroke-width="1.6"/>')
    for ln, ri, x, lx, w, e in placed:
        ty, h = lane_y[ln]; base = ty + 14
        ly = base + 16 + ri * RH
        col = LV[e[3]]
        tx = lx + 6
        out.append(f'<rect x="{lx:.1f}" y="{ly-7}" width="{w:.1f}" height="18" rx="3" fill="#fff" stroke="{col}" stroke-width="1"/>')
        if len(e) > 4 and e[4]:
            name, pc = PARTY[e[4]]
            pw = tw(name) * 0.85 + 8
            out.append(f'<rect x="{tx:.1f}" y="{ly-3.5}" width="{pw:.1f}" height="11" rx="5.5" fill="{pc}"/>')
            out.append(f'<text x="{tx+4:.1f}" y="{ly+5}" font-size="{FS*0.82:.1f}" font-weight="700" fill="#fff">{name}</text>')
            tx += pw + 4
        out.append(f'<text x="{tx:.1f}" y="{ly+5.5}" fill="#1c2b36">{html.escape(e[2])}</text>')
    if today:
        x = X(today)
        out.append(f'<line x1="{x:.1f}" y1="26" x2="{x:.1f}" y2="{H-4}" stroke="#b42318" stroke-width="1.4" stroke-dasharray="4 3"/>')
        out.append(f'<text x="{x-4:.1f}" y="40" text-anchor="end" font-size="9" font-weight="700" fill="#b42318">今天 2026/12/6</text>')
    out.append("</svg>")
    return "".join(out)

A = svg("2022-01-01", "2024-01-01",
  ["採購與執行", "政治與輿論", "監察與司法"],
  [
   ("2022-01-23", "採購與執行", "LINE 群組：「請速下訂單」", "L3"),
   ("2022-08-15", "採購與執行", "8/15 簽確認書，超思尚未設立", "L3"),
   ("2022-09-05", "採購與執行", "9/5 超思設立（資本額 50 萬）", "L2"),
   ("2023-03-14", "採購與執行", "3/14 開放多國進口", "L4"),
   ("2023-07-03", "採購與執行", "7/3 首批過期 55 萬顆", "L3"),
   ("2023-07-26", "採購與執行", "7/26 液蛋誤標「台灣」更正", "L3"),
   ("2023-09-27", "採購與執行", "9/27 過期累計 5,429 萬顆", "L3"),
   ("2023-02-24", "政治與輿論", "質疑超思停業期間（2/24–3/2）簽約", "L5", "kmt"),
   ("2023-08-29", "政治與輿論", "8/29 民報報導，爭議爆發", "L5"),
   ("2023-09-03", "政治與輿論", "9/3 徐巧芯：致癌、謀財害命", "L5", "kmt"),
   ("2023-09-06", "政治與輿論", "9/6 農業部公開合約、提告", "L4"),
   ("2023-09-19", "政治與輿論", "9/19 陳吉仲請辭、林聰賢同進退", "L4"),
   ("2023-09-22", "政治與輿論", "9/22 陳建仁立院報告", "L4", "dpp"),
   ("2022-08-25", "監察與司法", "8/25 驗資 50 萬隨即轉出（起訴指控）", "L2"),
   ("2022-09-06", "監察與司法", "9/6 委任書倒填（起訴指控）", "L2"),
   ("2023-10-27", "監察與司法", "10/27 監察院函北檢", "L3"),
  ],
  [("2022-03-01", "2022-05-31", "採購與執行", "亮采日本蛋 540 萬顆", "L3"),
   ("2022-08-01", "2022-11-30", "採購與執行", "超思現貨 2,540 萬顆", "L3"),
   ("2023-03-01", "2023-08-31", "採購與執行", "巴西蛋合約期間", "L4")])

B = svg("2023-12-01", "2027-01-01",
  ["銷毀與執行", "國會與政治", "監察院", "檢調與法院"],
  [
   ("2023-12-27", "銷毀與執行", "12/27 銷毀契約簽訂", "L3"),
   ("2024-03-11", "銷毀與執行", "3/11 開始運送", "L3"),
   ("2024-04-19", "銷毀與執行", "4/19 全數移至堆肥場", "L3"),
   ("2024-06-14", "國會與政治", "6/14 啟動國會調查", "L5", "tpp"),
   ("2024-07-15", "國會與政治", "7 月 立院調查專案小組成立", "L5"),
   ("2025-08-28", "國會與政治", "8/28 在野批「辦民不辦官」", "L5", "tpp"),
   ("2024-08-30", "監察院", "8/30 糾正農業部（5 糾正、6 改善）", "L3"),
   ("2025-03-13", "監察院", "3/13 彈劾張經緯，移懲戒法院", "L3"),
   ("2024-09-15", "檢調與法院", "9 月 搜索 14 處", "L4"),
   ("2024-10-28", "檢調與法院", "10/28 約談陳吉仲等三人", "L4"),
   ("2024-10-31", "檢調與法院", "10/31 吳諭非返台 300 萬交保", "L4"),
   ("2025-06-19", "檢調與法院", "6/19 邱毅誹謗案一審無罪", "L1"),
   ("2025-08-28", "檢調與法院", "8/28 起訴 3 人、5 官員簽結", "L2"),
   ("2025-09-30", "檢調與法院", "9/30 首次開庭，3 人否認", "L4"),
   ("2025-10-20", "檢調與法院", "10/20 延長限制出境", "L4"),
   ("2026-06-30", "檢調與法院", "6/30 科技監控期滿", "L4"),
  ],
  [("2023-12-27", "2024-04-19", "銷毀與執行", "", "L3"),
   ("2025-09-30", "2026-12-06", "檢調與法院", "", "L4")],
  today="2026-12-06")

LEG = ('<div class="small" style="margin-top:4px">點的顏色＝證據層級：'
       '<span class="lvl L1">判決</span><span class="lvl L2">起訴</span><span class="lvl L3">監察院</span>'
       '<span class="lvl L4">官方說法</span><span class="lvl L5">指控</span>｜橫條＝持續期間｜'
       '政黨色塊標示發言者或事件主角所屬政黨。</div>')

pA = ('<div class="page"><div class="bar"></div><div class="crumb">進口雞蛋案｜電腦版</div>'
      '<h1>時間軸（一）：2022–2023 進口、過期與爭議爆發</h1>'
      '<div class="lead">2019 年畜產會已透過吳諭非向日本伊勢食品進口雞蛋，是 2022 年再找同一窗口的由來。出處見第 13 頁〔1、2、6、7、10–14〕。</div>'
      + A + LEG +
      '<div class="box" style="margin-top:8px">讀法：上排是錢與蛋怎麼進來，中排是政治攻防，下排是之後被監察院或檢方認定有問題的節點。'
      '關鍵問題集中在 2022/8–9：簽確認書時超思還不存在，設立後又倒填委任書。</div>'
      '<div class="foot"><span>進口雞蛋案｜電腦版</span><b>03</b></div></div>')
pB = ('<div class="page"><div class="bar"></div><div class="crumb">進口雞蛋案｜電腦版</div>'
      '<h1>時間軸（二）：2024–2026 銷毀、監察與司法</h1>'
      '<div class="lead">紅色虛線為今天；一審自 2025/9/30 開庭，至今未見判決。出處見第 13 頁〔1–3、5、8、15–20、24〕。</div>'
      + B + LEG +
      '<div class="box" style="margin-top:8px">三條責任線：<b>行政</b>已有監察院糾正與彈劾，懲戒結果待查；<b>刑事</b>在一審審理；'
      '<b>政治</b>以 2023/9 首長請辭告一段落，但國會調查與輿論爭議持續。</div>'
      '<div class="foot"><span>進口雞蛋案｜電腦版</span><b>04</b></div></div>')

s = open("deep.html").read()
import re
pages = s.split("<!-- P")
# pages[3] is P3, pages[4] is P4
pages[3] = "3 -->\n" + pA + "\n\n"
pages[4] = "4 -->\n" + pB + "\n\n"
open("deep.html", "w").write("<!-- P".join(pages))

import datetime as dt, html, re
CLEAN = lambda t: re.sub(r'〔[^〕]*〕', '', t).strip()

LV = {"L1": "#1c2b36", "L2": "#b86414", "L3": "#1a6e6a", "L4": "#6b7780", "L5": "#a7b0b6"}
PARTY = {"kmt": ("國民黨", "#1f3a93"), "tpp": ("民眾黨", "#14a3a8"), "dpp": ("民進黨", "#1b9431"), "ldpp": ("民進黨政府任命", "#6fae7c"), "lkmt": ("國民黨政府任命", "#6f7fae"), "npp": ("時代力量", "#e0a800")}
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
            label = CLEAN(e[2])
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
        if len(ticks) <= 26 or tk.month in (1, 4, 7, 10):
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
        out.append(f'<text x="{tx:.1f}" y="{ly+5.5}" fill="#1c2b36">{html.escape(CLEAN(e[2]))}</text>')
    if today:
        x = X(today)
        out.append(f'<line x1="{x:.1f}" y1="26" x2="{x:.1f}" y2="{H-4}" stroke="#b42318" stroke-width="1.4" stroke-dasharray="4 3"/>')
        out.append(f'<text x="{x-4:.1f}" y="40" text-anchor="end" font-size="9" font-weight="700" fill="#b42318">今天 {int(today[:4])}/{int(today[5:7])}/{int(today[8:10])}</text>')
    out.append("</svg>")
    return "".join(out)


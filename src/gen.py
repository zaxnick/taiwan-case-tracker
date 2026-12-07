import html, subprocess, sys, json

P = {
 "dpp": '<span class="party dpp"><i></i>民進黨</span>',
 "kmt": '<span class="party kmt"><i></i>國民黨</span>',
 "tpp": '<span class="party tpp"><i></i>民眾黨</span>',
 "npp": '<span class="party npp"><i></i>時代力量</span>',
 "ldpp": '<span class="lean ldpp">親民進黨</span>',
 "lkmt": '<span class="lean lkmt">親國民黨</span>',
}
def tag(s):
    for k, v in P.items():
        s = s.replace("{" + k + "}", v)
    return s

LEGEND = ('<div class="legend small">政黨標示：' + " ".join(P.values()) +
          '｜實心＝黨員或代表該黨參選；虛線＝無黨籍或黨籍未查證，但曾任該黨政府政務官、或接受該黨提名徵召。'
          '常任文官與民間人士不推定立場。以色塊代替各黨正式黨徽。</div>')

def build(d, out):
    foot = lambda n: f'<div class="foot"><span>資料核對：2026-12-06｜{d["crumb"]}</span><b>{n:02d}</b></div>'
    head = lambda t, lead: (f'<div class="bar"></div><div class="crumb">公開證據整理 / {d["crumb"]}</div>'
                            f'<h1>{t}</h1><div class="lead">{lead}</div>')
    pages = []
    # p1 summary
    s = head(d["title"], d["lead"]) + LEGEND
    for h, b in d["summary"]:
        s += f"<h3>{h}</h3><p>{tag(b)}</p>"
    pages.append(s)
    # p2 timeline
    rows = "".join(f"<tr><td>{a}</td><td>{tag(b)}</td><td>{tag(c)}</td></tr>" for a, b, c in d["timeline"])
    pages.append(head("時間軸與當時官員", "日期以官方公告或主要媒體報導為準。") +
                 f'<table><tr><th style="width:13%">時間</th><th>事件</th><th style="width:30%">當時總統／院長／主管首長</th></tr>{rows}</table>')
    # p3 views
    v = head("各方立場", "各方說法並列，不代表本文立場；引述以公開發言為準。") + '<div class="grid g2">'
    v += f'<div class="card"><b class="t">支持或執行方的說法</b>{tag(d["pro"])}</div>'
    v += f'<div class="card"><b class="t">批評或反對方的說法</b>{tag(d["con"])}</div>'
    v += "</div>"
    if d.get("note"):
        v += f'<h3>立場變化</h3><p>{tag(d["note"])}</p>'
    pages.append(v)
    # p4 findings + sources
    f = head("官方調查結論、未解問題與來源", "查無資料不等於查無關係；未判決者不以犯罪論。")
    f += "<h3>已有的官方結論</h3><ul>" + "".join(f"<li>{tag(x)}</li>" for x in d["findings"]) + "</ul>"
    f += "<h3>仍待釐清</h3><ul>" + "".join(f"<li>{x}</li>" for x in d["open"]) + "</ul>"
    f += '<h3>來源</h3><div class="src">' + "<br>".join(d["sources"]) + "</div>"
    pages.append(f)
    body = "".join(f'<div class="page">{p}{foot(i+1)}</div>' for i, p in enumerate(pages))
    doc = (f'<!DOCTYPE html><html lang="zh-Hant"><head><meta charset="utf-8"><title>{d["title"]}</title>'
           f'<link rel="stylesheet" href="common.css"></head><body>{body}</body></html>')
    fn = out + ".html"
    open(fn, "w").write(doc)
    subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={out}.pdf", fn], stderr=subprocess.DEVNULL)

if __name__ == "__main__":
    data = json.load(open(sys.argv[1]))
    for name, d in data.items():
        build(d, name)

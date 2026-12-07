import json,re,shutil
PN={'dpp':'【民進黨】','kmt':'【國民黨】','tpp':'【民眾黨】','npp':'【時代力量】','ldpp':'【民進黨政府任命】','lkmt':'【國民黨政府任命】'}
LV={'L1':'〈判決〉','L2':'〈起訴〉','L3':'〈監察院〉','L4':'〈官方說法〉','L5':'〈指控〉'}
def t(s):
    s=str(s or '')
    for k,v in PN.items(): s=s.replace('{'+k+'}',v)
    for k,v in LV.items(): s=s.replace('['+k+']',v)
    return re.sub(r'<br\s*/?>','\n',s).replace('<b>','**').replace('</b>','**')
def tbl(head,rows):
    o='| '+' | '.join(head)+' |\n|'+'---|'*len(head)+'\n'
    for r in rows: o+='| '+' | '.join(t(x).replace('|','／').replace('\n',' ') for x in r)+' |\n'
    return o
def md(R,name):
    o=[f'# {name}',t(R.get('subtitle','')),'','> 標示：【黨名】＝事件當時黨籍；【某黨政府任命】＝無黨籍但受該黨政府任命，不代表個人立場。〔n〕＝來源編號，見文末。','']
    if R.get('kpis'): o+=['## 重點數字']+[f'- **{a}**：{t(b)}' for a,b in R['kpis']]+['']
    if R.get('conclusion'): o+=['## 重點結論']+[f'- **{a}**：{t(b)}' for a,b in R['conclusion']]+['']
    if R.get('bg_left'): o+=['## 背景與制度']+[f'### {a}\n{t(b)}' for a,b in R['bg_left']]+['']
    for a,xs in R.get('bg_right') or []: o+=[f'**{t(a)}**']+[f'- {t(x)}' for x in xs]+['']
    for tl in R.get('timelines') or []:
        o+=[f'## {tl["title"]}',t(tl.get('lead',''))]+[f'- {e[0]}｜{e[1]}｜{LV.get(e[3],"")}{PN.get(e[4],"") if len(e)>4 and e[4] else ""} {t(e[2])}' for e in sorted(tl['events'])]+([t(tl['note'])] if tl.get('note') else [])+['']
    for n in R.get('numbers') or []:
        o+=[f'## {n["title"]}',t(n.get('lead',''))]
        for col in n['cols']:
            for b in col:
                if b['type']=='bars': o+=[f'**{t(b["title"])}**']+[f'- {l}：{vs}' for l,vs,v in b['items']]+([t(b['note'])] if b.get('note') else [])
                elif b['type']=='stack': o+=[f'**{t(b["title"])}**']+[f'- {l}：{v}' for l,v in b['items']]+([t(b['note'])] if b.get('note') else [])
                elif b['type']=='box': o+=['> '+t(b['text']).replace('\n','\n> ')]
                elif b['type']=='table': o+=[f'**{t(b["title"])}**',tbl(b['head'],b['rows'])]
        o+=['']
    if R.get('reality'): o+=['## 官方說法與實際查核',tbl(['項目','官方或當事方說法','實際資料與出入','判斷','說明'],R['reality'])]
    if R.get('people'): o+=['## 人物與去向',tbl(['人物','職務','黨派','角色','結果與去向'],R['people']),t(R.get('people_note','')),'']
    if R.get('issues'): o+=['## 爭點對照',tbl(['爭點','指控','回應','認定','狀態'],R['issues'])]
    for a,xs in R.get('positions') or []: o+=[f'**{a}**']+[f'- {t(x)}' for x in xs]+['']
    if R.get('open'): o+=['## 仍待釐清']+[f'{i}. {t(x)}' for i,x in enumerate(R['open'],1)]+['']
    if R.get('notes'): o+=['## 判讀提醒']+[f'- {t(x)}' for x in R['notes']]+['']
    o+=['## 來源']+[f'{i}. {s}' for i,s in enumerate(R['sources'],1)]
    return '\n'.join(o)
def cites(strs):
    n=set()
    for s in strs:
        for g in re.findall(r'〔([0-9,，–\- ]+)〕',str(s)):
            for x in re.split('[,，]',g):
                p=[int(y) for y in re.split('[–-]',x.strip()) if y]
                if p: n.update(range(p[0],p[-1]+1))
    return sorted(n)
OUT='/mnt/user-data/outputs/md/'
J=json.load(open('web/cases.json',encoding='utf-8'))
for i,r in enumerate(J['reports'],2):
    R=json.load(open(f'web/reports/{r["slug"]}.json',encoding='utf-8'))
    open(f'{OUT}{i:02d}_{r["name"]}.md','w',encoding='utf-8').write(md(R,r['name']))
H=J['classify']['head'];doms=[]
for r in J['classify']['rows']:
    if r[2] not in doms: doms.append(r[2])
for i,d in enumerate(doms,1):
    rows=[r for r in J['classify']['rows'] if r[2]==d]
    o=[f'# 台灣案件與議題追蹤｜{d}（{len(rows)} 項）','','> 標示：【黨名】＝事件當時黨籍；【某黨政府任命】＝無黨籍但受該黨政府任命，不代表個人立場。〔n〕＝來源編號，見文末（與網頁總來源清單一致）。','']
    used=[]
    for r in rows:
        c=next((x for x in J['cases'] if x.get('key')==r[1]),None)
        o.append(f'## {r[1]}'); o.append(f'- **階段**：{r[0]}　**類型**：{r[3]}'+(f'　**判斷**：{c["v"]}' if c else ''))
        for h,v in zip(H[4:],r[4:]): o.append(f'- **{h}**：{t(v)}')
        if c:
            for k,v in c['rows']:
                if v not in r: o.append(f'- **{k}**：{t(v)}')
        o.append(''); used+=[*r,*(sum(c['rows'],[]) if c else [])]
    keys=[re.sub(r'（.*|案$','',r[1])[:4] for r in rows]
    rel=[x for x in J['reality'] if any(k and k in ''.join(map(str,x)) for k in keys)]
    if rel:
        o.append('## 相關的官方說法查核')
        for a,b,cc,v,n in rel: o.append(f'- **{t(a)}**（{v}）：說法｜{t(b)}；實際｜{t(cc)}；{t(n)}'); used+=[a,b,cc,n]
        o.append('')
    o.append('## 本檔引用的來源')
    for n in cites(used):
        if n<=len(J['sources']): o.append(f'{n}. {J["sources"][n-1]}')
    open(f'{OUT}01-{i}_{d}.md','w',encoding='utf-8').write('\n'.join(o))
shutil.copy('/mnt/user-data/outputs/src/lessons.md',OUT+'00_lessons.md')
print('ok')

import json,re,collections,glob,sys
FIX=set(json.load(open('/home/claude/verify/fixed_ids.json')))
res={}
for f in sorted(glob.glob('/home/claude/verify/g*_result.json'))+sorted(glob.glob('/home/claude/verify/r*_result.json')):
    for x in json.load(open(f)):
        old=res.get(x['id'])
        if old and x['result'] in('未查核',) : continue
        res[x['id']]=x
def first(s,n=110):
    s=(s or '').strip(); out=''
    for q in re.split(r'(?<=。)',s):
        if len(out)+len(q)>n and out: break
        out+=q
    return out
def skipped(x):
    r=x['result']; st=x.get('status','')
    return r in('未查核','不適用') or st=='未查' or ('額度' in (x.get('note','')+x.get('doc','')) and r not in('相符','有出入') and not x.get('url'))
by=collections.defaultdict(list)
for i,x in res.items(): by[i.split('.')[0]].append(x)
L=['\n# ===== 原始文件核對（2026/12/7，獨立查核者） =====',
'T8 = "關鍵數字證據核對（2026/12/7）"',
'H_VT = ["報告寫的", "核對依據", "等級", "結果"]',
'VT_LEAD = "由沒參與撰寫的查核者逐條對原始文件（判決書、法院與地檢署新聞稿、法規、主計總處等）。等級：文件（判決、法規、統計等原始文件）＞官方（只證明官方這樣說）＞媒體（只有新聞報導）。「原始文件未找到」不代表說法錯。"']
st=collections.Counter()
for slug,xs in by.items():
    src=[];rows=[];sk=0
    for x in sorted(xs,key=lambda y:y['id']):
        if skipped(x): sk+=1; continue
        r=x['result']; st[r]+=1
        urls=[u.strip() for u in re.split(r'\s*;\s*',x.get('url','') or '') if u.strip().startswith('http')][:2]
        cites=[]
        for u in urls:
            src.append(f"{x.get('doc') or '查核來源'}（2026/12/7 核對） {u}"); cites.append(f'+{len(src)}')
        basis=(x.get('doc') or '—')+('〔'+','.join(cites)+'〕' if cites else '')
        nt=first(x.get('note',''))
        res_t=r+(('：'+nt) if nt and r in('有出入','相符') else (('；'+nt) if nt else ''))
        if x['id'] in FIX: res_t+='（本次已依原始文件更正）' if x.get('tier')=='文件' else '（本次已依查得資料更正）'
        rows.append([x.get('claim','')[:70],basis,x.get('tier',''),res_t])
    if sk: rows.append(['其餘 %d 條'%sk,'搜尋額度用完，未查','—','下輪補查；未查不代表有誤'])
    if rows: L.append(f'vt({slug!r}, {json.dumps(src,ensure_ascii=False)}, {json.dumps(rows,ensure_ascii=False)})')
open('/home/claude/verify/vt_block.py','w').write('\n'.join(L)+'\n')
print(st, sum(1 for x in res.values() if skipped(x)))

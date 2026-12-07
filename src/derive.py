import json, re
KEYS=['kmt','dpp','tpp','npp','ldpp','none','nonpol']
LABEL={'kmt':'{kmt} 國民黨','dpp':'{dpp} 民進黨','tpp':'{tpp} 民眾黨','npp':'{npp} 時代力量','ldpp':'{ldpp} 民進黨政府任命','none':'無黨籍政治人物','nonpol':'非政治人物（軍官、公務員、業者）'}
def seed_persons(j):
    pm=j['party_matrix']; out=[]
    inv={v:k for k,v in LABEL.items()}
    for row in pm['rows']:
        k=inv.get(row[0])
        for ci,cell in enumerate(row[1:]):
            if cell.strip()=='—': continue
            for name in re.split('、(?![^（]*）)',cell):
                out.append([name.strip(),k,ci,''])
    return out
def build(j):
    if 'persons_status' not in j: j['persons_status']=seed_persons(j)
    P=j['persons_status']; head=j['party_matrix']['head']
    rows=[]
    for k in KEYS:
        cells=[]
        for ci in range(len(head)-1):
            names=[p[0] for p in P if p[1]==k and p[2]==ci]
            cells.append('、'.join(names) if names else '—')
        if any(c!='—' for c in cells): rows.append([LABEL[k]]+cells)
    j['party_matrix']['rows']=rows
    cnt={k:sum(1 for p in P if p[1]==k and p[2]==0) for k in KEYS}
    txt='、'.join(f"{LABEL[k].split(' ')[-1]} {cnt[k]} 人" for k in KEYS if cnt[k] and k!='nonpol')
    j['party_note']=("<b>讀法：</b>依事件當時身分歸類；被告發不等於涉案，簽結也不等於制度沒問題。"
        f"目前收錄的有罪確定人數：{txt}。這是挑選樣本，收錄多寡取決於已完成的報告，不能推論哪一黨比較常涉案。"
        "助理費案在各黨都很多，這裡只收錄已查到可靠報導的部分。"
        + (f"另有非政治人物 {cnt['nonpol']} 人（軍官、公務員、業者），不計入黨籍比較。" if cnt['nonpol'] else ''))
    # people_all & reality_all from reports
    pa=[];ra=[]
    for rep in j['reports']:
        try: R=json.load(open(f"web/reports/{rep['slug']}.json",encoding='utf-8'))
        except Exception: continue
        for p in R.get('people',[]):
            if len(p)>=5: pa.append(list(p[:5])+[rep['slug']])
        for r in R.get('reality',[]):
            if len(r)>=5: ra.append(list(r[:5])+[rep['slug']])
    j['people_all']=pa; j['reality_all']=ra
    return j
if __name__=='__main__':
    j=json.load(open('web/cases.json',encoding='utf-8'))
    P=None
    j=build(j)
    json.dump(j,open('web/cases.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(len(j['persons_status']),len(j['people_all']),len(j['reality_all']))

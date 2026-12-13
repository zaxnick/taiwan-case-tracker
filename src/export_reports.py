import sys, json, copy, importlib, re, glob, os
sys.path.insert(0, '.')
from tlsvg import svg as tl_svg
MODS = ['d_laf', 'd_scam', 'd_oil', 'd_art', 'd_fuku', 'd_racto', 'd_vaccine', 'd_kp']
KEYS = ['name','subtitle','kpis','conclusion','bg_left','bg_right','timelines','numbers','cases','reality','people','people_note','issues','positions','open','notes','sources']
def all_D():
    import d_deep
    import d_upd
    Ds = [d_upd.apply(d_deep.apply(copy.deepcopy(importlib.import_module(m).D))) for m in MODS]
    import d_fee, d_rest
    import d_policy
    Ds += [renumber(d_upd.apply(copy.deepcopy(D))) for D in d_fee.ALL + d_rest.ALL + [d_deep.apply(copy.deepcopy(x)) for x in d_policy.ALL] + __import__("d_dpp").ALL + __import__("d_kmt").ALL + __import__("d_tnpv").ALL + [x for x in __import__("d_new3").ALL if x["slug"]!="oil_bap"] + __import__("d_av").ALL + __import__("d_alleg").ALL + __import__("d_india").ALL + __import__("d_birth").ALL]
    return Ds

PAT = re.compile(r'〔([0-9,]+)〕')
def _walk(x, f):
    if isinstance(x, str): return f(x)
    if isinstance(x, list): return [_walk(i, f) for i in x]
    if isinstance(x, tuple): return tuple(_walk(i, f) for i in x)
    if isinstance(x, dict): return {k: (_walk(v, f) if k not in ('sources', 'slug') else v) for k, v in x.items()}
    return x
def renumber(D):
    used = []
    def collect(t):
        for m in PAT.findall(t):
            for n in m.split(','):
                n = int(n)
                if n not in used: used.append(n)
        return t
    _walk(D, collect)
    order = sorted(used)
    mp = {o: i + 1 for i, o in enumerate(order)}
    D2 = _walk(D, lambda t: PAT.sub(lambda m: '〔' + ','.join(str(mp[int(n)]) for n in m.group(1).split(',')) + '〕', t))
    D2['sources'] = [D['sources'][o - 1] for o in order]
    return D2
def export(D):
    out = {k: copy.deepcopy(D.get(k)) for k in KEYS if D.get(k) is not None}
    for t in out.get('timelines', []):
        if t.get('start'):
            t['svg'] = tl_svg(t['start'], t['end'], t['lanes'], t['events'], t.get('spans', []), today=t.get('today'))
        t.pop('start', None); t.pop('end', None)
    json.dump(out, open(f"web/reports/{D['slug']}.json", 'w', encoding='utf-8'), ensure_ascii=False)
def build_search():
    TAG=re.compile(r'\{(dpp|kmt|tpp|npp|ldpp|lkmt)\}|〔[0-9,]+〕|\[L[1-5]\]|<[^>]+>')
    idx={}
    for f in sorted(glob.glob('web/reports/*.json')):
        R=json.load(open(f,encoding='utf-8')); parts=[]
        def walk(x,k=''):
            if k in ('sources','svg','slug'): return
            if isinstance(x,str): parts.append(TAG.sub('',x))
            elif isinstance(x,dict): [walk(v,kk) for kk,v in x.items()]
            elif isinstance(x,(list,tuple)): [walk(v,k) for v in x]
        walk(R)
        idx[os.path.basename(f)[:-5]]=re.sub(r'\s+',' ',' '.join(parts))
    json.dump(idx,open('web/search.json','w',encoding='utf-8'),ensure_ascii=False)
if __name__ == '__main__':
    j = json.load(open('web/cases.json', encoding='utf-8'))
    have = {r['slug'] for r in j['reports']}
    for D in all_D():
        export(D)
        if D['slug'] not in have:
            j['reports'].append({'slug': D['slug'], 'name': D['name'], 'subtitle': D['subtitle']})
    json.dump(j, open('web/cases.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    build_search()
    import derive
    j=json.load(open('web/cases.json', encoding='utf-8')); derive.build(j)
    json.dump(j, open('web/cases.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(j["reports"]))
    import d_upd; [print("MISS", m) for m in d_upd.MISS]

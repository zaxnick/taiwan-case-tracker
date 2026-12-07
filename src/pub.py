# 用法：python3 pub.py "<commit 訊息>"  —— 匯出、渲染有改的 PDF、同步 repo 並推送、建分類樹與壓縮檔，列出要寫回桌面的檔案
import sys, os, json, shutil, subprocess, glob, hashlib, zipfile
EGG='/home/claude/egg'; REPO='/home/claude/taiwan-case-tracker'; OUT='/mnt/user-data/outputs'
os.chdir(EGG); sys.path.insert(0, EGG)
subprocess.run(['python3','export_reports.py'],check=True)
subprocess.run(['python3','export_md.py'],check=True)
import export_reports as e, gen_deep
j=json.load(open('web/cases.json',encoding='utf-8'))
NUM={'國安與國防':'01','AI 與數位':'02','能源與電價':'03','社福與人口':'04','食安、防疫與貿易':'05','打詐政策與詐騙案':'06','洗錢與水房':'07','政治人物貪瀆與選舉':'08','公安事故':'09','政府採購與綠能弊案':'10','財政與預算':'11'}
FOLD={'01':'01_國安與國防','02':'02_AI與數位','03':'03_能源與電價','04':'04_社福與人口','05':'05_食安與防疫與貿易','06':'06_打詐政策與詐騙案','07':'07_洗錢與水房','08':'08_政治人物貪瀆','09':'09_公安事故','10':'10_政府採購與綠能弊案','11':'11_財政與預算'}
cat={}
for title,_,slugs in j['report_cats']:
    t=title.split('（')[0]; n=NUM[t]
    for s in slugs: cat.setdefault(s,[]).append(FOLD[n])
cat.setdefault('laf',[]).append('08_政治人物貪瀆')
st_path='/home/claude/tools/state.json'
state=json.load(open(st_path)) if os.path.exists(st_path) else {}
changed=[]
for D in e.all_D():
    s=D['slug']; h=hashlib.md5(open(f'web/reports/{s}.json','rb').read()).hexdigest()
    ch = state.get(s)!=h
    if ch or not glob.glob(f"out/{D['name']}_*.pdf"):
        gen_deep.render(D)
    if ch: changed.append(s); state[s]=h
json.dump(state,open(st_path,'w'))
# 分類樹
tree=f'{OUT}/pdf'; commits=[]
name={r['slug']:r['name'] for r in j['reports']}
for s,folders in cat.items():
    for kind in ('電腦版','手機版'):
        src=f"out/{name[s]}_{kind}.pdf"; fn=f"{name[s].replace('、','與')}_{kind}.pdf"
        for f in folders:
            d=f'{tree}/{kind}/{f}'; os.makedirs(d,exist_ok=True); shutil.copy(src,f'{d}/{fn}')
            if s in changed: commits.append((f'{d}/{fn}', f'C:\\Users\\皓顥\\Desktop\\台灣議題查核報告\\{kind}\\{f}\\{fn}'))
# repo
for f in ['cases.json','search.json','index.html']: shutil.copy(f'web/{f}',f'{REPO}/{f}')
for f in glob.glob('web/reports/*.json'): shutil.copy(f,f'{REPO}/reports/')
for f in glob.glob('*.py')+glob.glob('*.css'): shutil.copy(f,f'{REPO}/src/')
shutil.copy(f'{OUT}/src/lessons.md',f'{REPO}/src/lessons.md')
for f in glob.glob('*.py')+glob.glob('*.css'): shutil.copy(f,f'{OUT}/src/')
g=lambda *a: subprocess.run(['git','-C',REPO]+list(a),capture_output=True,text=True)
g('add','-A')
msg=(sys.argv[1] if len(sys.argv)>1 else '更新')+'\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01EriRkAfD9meW1g6xHxN8rU'
r=g('-c','user.name=zaxnick','-c','user.email=zaxnick@users.noreply.github.com','commit','-q','-m',msg); print('commit:',r.stdout.strip() or r.stderr.strip()[:200])
r=g('-c','push.negotiate=true','push','-q','origin','HEAD'); print('push rc',r.returncode,r.stderr.strip()[-300:])
# zip
zp=f'{OUT}/台灣議題查核_Claude完整版.zip'
with zipfile.ZipFile(zp,'w',zipfile.ZIP_DEFLATED) as z:
    for p in glob.glob(f'{tree}/**/*.pdf',recursive=True): z.write(p,os.path.relpath(p,tree))
    for p in glob.glob(f'{OUT}/src/*'): z.write(p,'src/'+os.path.basename(p))
    for p in glob.glob(f'{OUT}/md/*'): z.write(p,'md/'+os.path.basename(p))
print('changed',changed); print('zip',os.path.getsize(zp))
json.dump(commits,open('/home/claude/tools/commits.json','w'),ensure_ascii=False)
print('commits',len(commits))

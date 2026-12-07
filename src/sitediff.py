import json,hashlib,glob,os,sys
W='/home/claude/egg/web'; P='/home/claude/tools/site_sha.json'
old=json.load(open(P)) if os.path.exists(P) else {}
cur={}
for f in ['cases.json','search.json','index.html']+[os.path.relpath(x,W) for x in glob.glob(W+'/reports/*.json')]:
    cur[f]=hashlib.sha256(open(f'{W}/{f}','rb').read()).hexdigest()
if len(sys.argv)>1 and sys.argv[1]=='save': json.dump(cur,open(P,'w')); print('saved'); sys.exit()
print(json.dumps([{'as':f,'path':f'{W}/{f}'} for f in cur if old.get(f)!=cur[f]]))

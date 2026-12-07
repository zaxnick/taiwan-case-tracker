p='/home/claude/egg/d_upd.py'; s=open(p).read()
rows=[l for l in open('/home/claude/verify/vt_block.py').read().split('\n') if l.startswith('vt(')]
a=s.index('# --- VT ROWS BEGIN\n')+len('# --- VT ROWS BEGIN\n'); b=s.index('# --- VT ROWS END')
s=s[:a]+'\n'.join(rows)+'\n'+s[b:]
open(p,'w').write(s); print(len(rows))

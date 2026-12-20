# Usage: python3 -I metrics.py <dir with repos/<i> clones, i = index in projects.json> <projects.json> <out.csv>
import json, os, re, sys, csv
root=sys.argv[1]; projs=json.load(open(sys.argv[2]))
win={'Tensile':'W1','fevm-replay':'W2','exhaust':'W3'}
short={'FeCheck@Xuefeng-Zhu','AnyOrder','Assay','exhaust','Fe Codec','Fe Compatibility','FeCheck (Xuefeng-Zhu)','felony','Ferrotype','fevm-replay','Pacioli','Sparktest','Tensile','Typed CEI'}
EXT={'.fe':'fe','.rs':'rust','.sol':'sol','.ts':'ts','.tsx':'ts','.js':'js','.jsx':'js','.py':'py','.html':'html','.css':'css','.sh':'sh','.go':'go','.circom':'circom','.nr':'noir','.lean':'lean','.md':'md'}
SKIP={'node_modules','.git','target','dist','build','out','vendor','lib','.next','pkg'}
rows=[]
for i,p in enumerate(projs):
    d=os.path.join(root,str(i))
    r={'i':i,'name':p['name'],'_k':p['name']+('@Xuefeng-Zhu' if 'Xuefeng' in p['repo'] else ''),'tier':win.get(p['name'],'S' if (p['name'] in short or ('Xuefeng' in p['repo'])) else '-')}
    if not os.path.isdir(os.path.join(d,'.git')) or len(os.listdir(d))<=1: r['missing']=1; rows.append(r); continue
    loc={}; files={}; fe_src=''; tests=0; mdwords=0
    for dp,dn,fn in os.walk(d):
        dn[:]=[x for x in dn if x not in SKIP]
        for f in fn:
            ext=os.path.splitext(f)[1].lower(); k=EXT.get(ext)
            if not k: continue
            path=os.path.join(dp,f)
            try: t=open(path,errors='ignore').read()
            except: continue
            if len(t)>2_000_000: continue
            n=t.count('\n'); loc[k]=loc.get(k,0)+n; files[k]=files.get(k,0)+1
            if k=='fe': fe_src+=t+'\n'
            if k=='md': mdwords+=len(t.split())
    readme=''
    for c in ['README.md','readme.md','Readme.md']:
        if os.path.exists(os.path.join(d,c)): readme=open(os.path.join(d,c),errors='ignore').read()
    allmd=readme
    r.update({f'loc_{k}':v for k,v in loc.items()})
    r['fe_files']=files.get('fe',0)
    r['fe_tests']=len(re.findall(r'#\[test',fe_src))
    r['uses']=len(re.findall(r'\buses\s*\(',fe_src))
    r['const_fn']=len(re.findall(r'\bconst fn\b',fe_src))
    r['const_generic']=len(re.findall(r'<[^>\n]*\bconst\s+\w+\s*:',fe_src))
    r['traits']=len(re.findall(r'^\s*(pub\s+)?trait\s',fe_src,re.M))
    r['impls']=len(re.findall(r'^\s*impl\b',fe_src,re.M))
    r['contracts']=len(re.findall(r'^\s*(pub\s+)?contract\s',fe_src,re.M))
    r['msg']=len(re.findall(r'^\s*(pub\s+)?msg\s',fe_src,re.M))
    r['readme_words']=len(readme.split()); r['md_words']=mdwords
    rl=readme.lower()
    r['video']=int(bool(re.search(r'youtu|loom\.com|vimeo|\.mp4|video',rl)))
    r['live']=int(bool(re.search(r'vercel\.app|netlify|github\.io|pages\.dev|live demo|playground|https?://[a-z0-9-]+\.(app|xyz|dev|io)\b',rl)))
    r['explorer']=int(bool(re.search(r'etherscan|sourcify|blockscout|arbiscan|basescan|sepolia',rl)))
    r['wasm']=int('wasm' in rl or 'webassembly' in rl); r['native']=int('native' in rl)
    r['ci']=int(os.path.isdir(os.path.join(d,'.github','workflows')))
    r['bugs_reported']=len(set(re.findall(r'argotorg/fe/(?:issues|pull)/\d+|fe-lang/fe/(?:issues|pull)/\d+',allmd)))
    r['bench']=int(bool(re.search(r'\bgas\b',rl)) and bool(re.search(r'solidity|solady|openzeppelin',rl)))
    r['ai_disclosed']=int(bool(re.search(r'\b(ai|claude|codex|gpt|copilot|llm)\b',rl)))
    r['first_heading']=next((l for l in readme.splitlines() if l.strip()),'')[:80]
    rows.append(r)
keys=sorted({k for r in rows for k in r},key=lambda k:(k not in('i','name','tier'),k))
w=csv.DictWriter(open(sys.argv[3],'w'),fieldnames=keys); w.writeheader(); [w.writerow(r) for r in rows]

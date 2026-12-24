import json,re,subprocess,sys,os,tempfile
shows={s['n']:s for s in json.load(open('/tmp/dk/c/shows.json'))}
R='/tmp/dkrepo/social/p'
def words(sl):
    t=' '.join(str(sl.get(k,'')) for k in ('title','sub','body','cta','note'))
    return len(re.sub('<[^>]+>','',t).split())
def build(n):
    d=f'{R}/{n:03d}'; imgs=sorted(f for f in os.listdir(d) if f.startswith('t') and f.endswith('.jpg'))
    sl=shows[n]['slides']
    if len(sl)!=len(imgs): print('MISMATCH',n,len(sl),len(imgs))
    durs=[]
    for i,img in enumerate(imgs):
        w=words(sl[i]) if i<len(sl) else 8
        x=min(7.0,max(3.0,1.5+w/3.0))
        if i==len(imgs)-1: x=max(x,4.0)
        durs.append(round(x,1))
    tot=sum(durs); lst=tempfile.mktemp()
    with open(lst,'w') as f:
        for img,x in zip(imgs,durs): f.write(f"file '{d}/{img}'\nduration {x}\n")
        f.write(f"file '{d}/{imgs[-1]}'\n")
    m='/tmp/dk/music/'+'abc'[n%3]+'.m4a'
    subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',lst,'-i',m,'-map','0:v','-map','1:a',
      '-vf','scale=1080:1920,format=yuv420p,fps=30','-c:v','libx264','-preset','veryfast','-crf','23',
      '-af',f'afade=t=out:st={tot-2}:d=2','-c:a','aac','-b:a','160k','-t',str(tot),'-movflags','+faststart',f'{d}/v.mp4'],check=True)
    os.remove(lst); return durs,tot
ns=[int(a) for a in sys.argv[1:]] or sorted(shows)
for n in ns:
    durs,tot=build(n); print(n,round(tot,1),durs)

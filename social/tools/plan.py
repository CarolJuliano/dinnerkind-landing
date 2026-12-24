import json,os,sys,datetime as dt
S=json.load(open('/tmp/dk/c/shows.json'))
import json as _j; _a=_j.load(open('/tmp/dk/c/assign.json')); slots=[_a[str(i)] for i in range(1,len(_a)+1)]
R='https://raw.githubusercontent.com/caroljuliano/dinnerkind-landing/claude/project-thread-u0nvod/social/p/'
a0,a1=int(sys.argv[1]),int(sys.argv[2])  # 1-based show numbers inclusive
for s in S:
    k=s['n']
    if not(a0<=k<=a1): continue
    n=f"{k:03d}"; nf=len([f for f in os.listdir('/tmp/dkrepo/social/p/'+n) if f.startswith('f')])
    slot=slots[k-1]; pd={"dateTime":slot,"timezone":"America/New_York"}; t=s['title']; c=s['caption']
    f=[R+n+f'/f{j:02d}.jpg' for j in range(1,nf+1)]; tt=[R+n+f'/t{j:02d}.jpg' for j in range(1,nf+1)]
    A={"providers":[{"network":"instagram"},{"network":"facebook"},{"network":"threads"}],"publicationDate":pd,"text":c+"\n\nFree on iPhone and Android: dinnerkindapp.com\n\n#mealplanning #dinnerideas #busyparents","media":f,"instagramData":{"type":"POST"},"facebookData":{"type":"POST"},"threadsData":{}}
    B={"providers":[{"network":"tiktok"}],"publicationDate":pd,"text":c+"\n\ndinnerkindapp.com (link in bio)\n\n#mealplanning #dinnerideas #busymom #grocerylist #foodtok","media":tt,"tiktokData":{"privacyOption":"PUBLIC_TO_EVERYONE","title":t[:90],"autoAddMusic":True,"photoCoverIndex":0}}
    C={"providers":[{"network":"youtube"},{"network":"pinterest"}],"publicationDate":pd,"text":c+" Free on iPhone and Android: dinnerkindapp.com","media":[R+n+'/v.mp4'],"youtubeData":{"title":t[:90]+" #shorts","type":"short","privacy":"public","tags":["meal planning","dinner ideas","grocery list","food waste"],"category":"HOWTO_STYLE","madeForKids":False,"isAiGeneratedContent":False},"pinterestData":{"boardId":"266134727919554323","pinTitle":t[:100],"pinLink":f"https://dinnerkindapp.com/?ad=s{n}","pinNewFormat":False,"isAiGenerated":False,"isAiGeneratedPerson":False}}
    off='-05:00'
    for x in (A,B,C): print(f"{n} {slot}{off}\n{json.dumps(x,separators=(',',':'))}")

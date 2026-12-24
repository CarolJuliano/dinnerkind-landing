import json,os,re,glob,sys
D='/mnt/project-files/socials/cashcurb/tiktok-slideshows-2026-12-23/'
dirs=sorted(d for d in os.listdir(D) if os.path.isdir(D+d) and d[:2].isdigit())
TITLES={1:'Cash stuffing without the cash',2:'How much can you spend today?',3:'5 budgeting mistakes that drain your paycheck',4:'The 100 envelope challenge, explained',5:'How to budget without your bank password',6:'3 ways to split your paycheck',7:'5 sinking funds for surprise bills',8:'The 52-week savings challenge, explained',9:'POV: You still have money left at month end',10:'7 weird budgeting habits that actually work'}
def posts(n,date):
    d=dirs[n-1]; cap=open(D+d+'/caption.txt').read().strip()
    tags=' '.join(re.findall(r'#\w+',cap)); body=re.sub(r'\s*#\w+','',cap).replace('Not financial advice.','').strip()
    base=f'https://raw.githubusercontent.com/caroljuliano/dinnerkind-landing/claude/project-thread-l2iozg/social/cashcurb/p/{n:02d}/'
    imgs=[base+os.path.basename(f) for f in sorted(glob.glob(f'/tmp/cc/social/cashcurb/p/{n:02d}/*.jpg'))]
    pd={'dateTime':date,'timezone':'America/New_York'}
    tk={'autoPublish':True,'draft':False,'providers':[{'network':'tiktok'},{'network':'threads'}],'publicationDate':pd,'media':imgs,
        'text':f'{body} Free on the App Store: cashcurbapp.com (link in bio). Not financial advice. {tags}',
        'tiktokData':{'title':TITLES[n],'autoAddMusic':True,'privacyOption':'PUBLIC_TO_EVERYONE','photoCoverIndex':0},'threadsData':{}}
    vid={'autoPublish':True,'draft':False,'providers':[{'network':'instagram'},{'network':'facebook'},{'network':'youtube'},{'network':'pinterest'}],'publicationDate':pd,'media':[base+'v.mp4'],
        'text':f'{body} Free on the App Store: cashcurbapp.com. Not financial advice. {tags}',
        'instagramData':{'type':'REEL','showReelOnFeed':True},'facebookData':{'type':'REEL'},
        'youtubeData':{'title':TITLES[n]+' #shorts','type':'short','privacy':'public','madeForKids':False,'category':'HOWTO_STYLE'},
        'pinterestData':{'boardId':'250161022991104140','pinTitle':TITLES[n],'pinLink':'https://cashcurbapp.com'}}
    return tk,vid
if __name__=='__main__':
    n=int(sys.argv[1]); date=sys.argv[2]
    tk,vid=posts(n,date)
    print(json.dumps(tk)); print(json.dumps(vid))

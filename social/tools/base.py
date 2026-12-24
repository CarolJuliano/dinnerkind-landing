import json
def H(t,sub,p): return dict(type='hook',title=t,sub=sub,photo=p)
def I(n,t,b,p): return dict(type='item',num=n,title=t,body=b,photo=p)
def T(t,b,p): return dict(type='text',title=t,body=b,photo=p)
def P(t,b,screen,p): return dict(type='phone',title=t,body=b,screen=screen,photo=p)
def C(line=None,screen='this-week.jpg',p='variety.jpg'):
    return dict(type='cta',title=line or 'Dinnerkind plans 7 dinners that <em>share groceries</em>, with one list sorted by aisle.',screen=screen,photo=p)
SHOWS=[]
def S(n,name,slides,caption,title):
    SHOWS.append(dict(n=n,file=f'{n:03d} {name}',slides=slides,caption=caption,title=title))

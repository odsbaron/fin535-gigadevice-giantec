"""FIN535 复核。单位百万元、百万股。只读修订稿，运行 uv run --no-project python 独立复算.py。"""
from pathlib import Path
import json,csv,math,zipfile
root=Path(__file__).resolve().parents[2]
base=root/'Report'/'Supporting files'
def csvread(name):
    with (base/(name+'.csv')).open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def same(n,m,tol=1e-5):
    assert abs(n-float(m))<tol,(n,m)
s=next((root/'Presentation').glob('*.html')).read_text()
D=json.JSONDecoder().raw_decode(s.split('const D=',1)[1])[0]
slides=json.JSONDecoder().raw_decode(s.split('slides.push(...',1)[1])[0]
print('Slide count / total seconds / notes word count through slide 29',len(slides),sum(x['sec'] for x in slides),sum(len(x['notes'].split()) for x in slides[:-1]))
A,T,Q,I,F=703.971427,159.653694,97.2,221.32,81.
# Explicit cash flows, terminal value, residual stub.
prices={}
for issuer,num,code in [('GigaDevice',A,'03'),('Giantec',T,'01')]:
    for cname,key in zip(('Downside','Base','Upside'),('下行','基准','上行')):
        t=next(t for t in csvread('Inputs/'+code+'/情景结果') if t['情景']==key)
        raw=next(j for j in csvread('Inputs/03/口径对照') if j['情景']==key and j['经营现金率']=='0.15') if code=='03' else t
        w,g,roic=map(float,[t['WACC'],t['永续g'],t['稳态ROIC']])
        f4,bridge=100*float(raw['四季度FCFF']),100*float(raw['净调整'])
        pv=[]
        for row in csvread('Annual cash flows'):
            if row['Issuer']!=issuer or row['Case']!=cname:continue
            n,d,cap,wc=map(float,[row['NOPAT'],row['D&A'],row['Capex'],row['Increase in operating WC and cash']])
            cf=n+d-cap-wc
            same(cf,row['FCFF']);pv.append(cf)
        assert len(pv)==5
        def dcf(w,g):
            total=n*(1+g)*(1-g/roic)/(w-g)
            for cf in reversed(pv):total=(total+cf)/(1+w)
            return (bridge+(total+f4*16/92)/(1+w)**(16/365))/num
        v=dcf(w,g)
        prices[issuer,cname]=v
        same(v,float(raw['归母股权'])*100/num)
        print(issuer,cname,round(v,5))
        if issuer=='Giantec' and cname=='Base':
            for rate in [.09,.10,.11,w,.13]:
                print('Grid',rate,[round(dcf(rate,gr),2) for gr in (.015,.025,.035)])
h=csvread('Price history')
assert D['dates']==[i['Date'] for i in h[-120:]]
assert D['prices']==[float(i['Giantec close']) for i in h[-120:]]
for k in (20,30,60,120):
    window=h[-k:];p=sum(float(n['Giantec turnover RMB']) for n in window)/sum(float(n['Giantec volume shares']) for n in window)
    print(k,'VWAP, premium %, above bid',round(p,3),round(100*(Q/p-1),3),sum(float(n['Giantec close'])>Q for n in window))
stub=16/365
def pv(v,r=.1):return sum(x/(1+r)**(k+1+stub) for k,x in enumerate(v))
pool=sum(float(r['较小额亿元']) for r in csvread('Inputs/04/费用对读'))*100
save=pv([.5]+[1]*4)*pool*.85*.25
M=pv([v*6.7066 for v in (688.5,726.7,793.9,923,923)])
cost=42+29.26890111
mixed=M*.1*.2*(1-.5/1.1)+save-cost
only=M*.1*.2/11-cost
synergies={'Costs only':-cost,'No cost or benefit':0,'Overlap only':save-cost,'Mixed':mixed,'Mixed delayed':M*.1*.2*.5/1.1+save-cost,'Stretch':M*.25*.30+2*save-cost,'Timing only':only+save,'Lost access':-M*.1*.2/1.1-cost}
print('Saved / pure timing after costs / with savings / mixed / stretch',save,only,only+save,mixed,synergies['Stretch'])
print('Annual premium FV threshold as of Dec15/Dec31',(Q-F)*T/pv([1]*5),(Q-F)*T/(pv([1]*5)*1.1**stub))
combos={}
for v,y,c,a,b,syn,*other in D['deals']:
    same(syn,synergies[y])
    assert combos.setdefault((v,y),(a,b,syn))==(a,b,syn)
    if v=='Base':
        same(a,prices['GigaDevice','Base']);same(b,prices['Giantec','Base'])
    if v=='High target':same(b,prices['Giantec','Upside'])
K0=14962.43962646-217.1125-195.0921-12480.23436486*6/9
K=K0-cost
def calc(c,a,b,s):
    x=Q*(1-c)*T/I
    C=c*Q*T
    P=(a*A+b*T+s-C)/(A+x)
    gain=(P-a)*A
    seller=c*Q+(1-c)*Q*P/I
    same(gain+T*(seller-b),s)
    return gain,seller,C,x
assert len(combos)==40 and len(D['deals'])==120
for v,y,c,a,b,syn,*other in D['deals']:
    gain,proceeds,C,x=calc(c,a,b,syn)
    for n,m in [(gain,other[-2]),(proceeds,other[-3]),(C,other[0]),(x,other[1])]:same(n,m)
tot=[0]*6
for r in csvread('Financing grid'):
    v=r['Valuation'];y=r['Synergy'];m=float(r['Cash fraction'])
    g,u,C,x=calc(m,*combos[v,y])
    same(g,r['Buyer NPV']);same(u,r['Seller RMB per share'])
    k=K0 if y=='No cost or benefit' else K
    same(k-C,r['Internal surplus']);same(max(0,C-k),r['Required external funding'])
    tests=g>=0 and u>=81
    assert str(tests and C<=k)==r['All tests internal funds']
    assert str(tests and C<=k+1200)==r['All tests with assumed 1200 facility']
    for i,z in enumerate([True,tests and C<=K,tests and C<=K+1200,tests and C<=k,tests and C<=k+1200,(C<=K)!=(C<=k)]):tot[i]+=int(z)
print('Rows / no credit / credit / corrected no credit / corrected credit / internal test flips',tot)
assert tot==[4040,0,2,0,2,5],tot
print('No costs: K, K0, cash required for 40%, corrected surplus',K,K0,.4*Q*T,K0-.4*Q*T)
print('Fractions',K/(Q*T),K0/(Q*T),(K+1200)/(Q*T))
def cutoff(f):
    l,r=0,1
    for i in range(70):
        m=(l+r)/2
        if f(m)<0:l=m
        else:r=m
    return r
for (v,y),params in combos.items():
    k=K0 if y=='No cost or benefit' else K
    lower=cutoff(lambda c:calc(c,*params)[1]-F)
    assert calc(lower,*params)[0]<0 or lower*Q*T>k
    if calc(lower,*params)[0]>=0:
        print('Feasible for both parties',v,y,'minimum cash %',100*lower,'funding required',lower*Q*T-k)
a,b,s=combos['High target','Stretch']
for c in [.3969,.4662,.47,(K+1200)/(Q*T),.5]:
    g,u,C,x=calc(c,a,b,s)
    req_b=C+x*a-T*b
    req_s=(F*T-C)*(A+x)/x-(A*a+T*b-C)
    print('cash % / NPV / seller / cash gap / buyer req / seller req / order share %',100*c,g,u,C-K,req_b,req_s,100*(max(req_s,req_b)+cost-2*save)/(.30*M))
for prop in [1,.8,.75]:
    print('47%, orders realized',prop,calc(.47,a,b,M*.25*prop*.3+2*save-cost)[:2])
print('Beta low case, cash limits and credit headroom reflect classroom assumptions only.')
orders=csvread("Order sensitivity")
assert len(orders)==15
for r in orders:
    c=float(r['Cash fraction'])
    realized=float(r['Stretch order realization'])
    syn=M*.25*realized*.30+2*save-cost
    gain,proceeds,cash,x=calc(c,a,b,syn)
    same(syn,r['Net synergy'])
    same(proceeds,r['Seller RMB per share'])
    same(gain,r['Buyer NPV'])
    for key,fn in [('Buyer break-even S',lambda v:calc(c,a,b,v)[0]),('Seller floor S',lambda v:calc(c,a,b,v)[1]-F)]:
        same(fn(float(r[key])),0)
    joint=max(float(r['Buyer break-even S']),float(r['Seller floor S']))
    same(joint,r['Joint minimum S'])
    same((joint+cost-2*save)/(.30*M),r['Required basket share'])
assert len(slides)==30 and sum(d['sec'] for d in slides)==870
print("Independent tests passed for 15 order cases, 120 transactions and 4,040 funding checks.")


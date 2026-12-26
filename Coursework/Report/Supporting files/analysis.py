"""Replay the two stand-alone models, the mixed payment and the crossover conditions.
Units in this file are RMB millions or million shares unless a price is specified.
Run with uv run --no-project python analysis.py in the Supporting files folder.
"""
from pathlib import Path
import csv, math
here=Path(__file__).resolve().parent
project=here.parents[1]
root=here/'Inputs'
def read(name,folder=root):
    with (folder/(name+'.csv')).open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def save(name,h,rows):
    with (here/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(h.split('|'));w.writerows(rows)
def get(rows,**kw):
    sel=[r for r in rows if all(str(v)==r[k] for k,v in kw.items())]
    assert len(sel)==1,kw
    return sel[0]
def num(row,name):return float(row[name])*100
def check(x,y,tol=.0001):
    assert abs(x-y)<tol,(x,y)
A=703.971427
T=159.653694
F=81.
Q=F*1.20
I=221.32
c=.5
stub=16/365
names=['Downside','Base','Upside']
caselist=['下行','基准','上行']
op={}; values={}; series={}; annual=[]
for k in ['GigaDevice','Giantec']:
    buy=k=='GigaDevice'
    size=A if buy else T
    for case,name in zip(caselist,names):
        folder='03/' if buy else '01/'
        years=[i for i in read(folder+'逐年明细') if i['情景']==case]
        rr=get(read(folder+'情景结果'),情景=case)
        data=get(read('03/口径对照'),情景=case,经营现金率='0.15') if buy else rr
        r=float(rr['WACC']);g=float(rr['永续g']);roic=float(rr['稳态ROIC'])
        fc=[];y0=years[0]
        for t,z in enumerate(years[1:],1):
            d=num(z,'折旧摊销' if buy else '折摊')
            wc=num(z,'营运资金增加')+.15*(num(z,'收入')-num(years[t-1],'收入')) if buy else num(z,'储备与营运资金增量')
            cf=num(z,'NOPAT')+d-num(z,'资本支出')-wc
            test=num(get(read('03/留存变动'),情景=case,经营现金率='0.15',年份=t+2026),'扣除后FCFF') if buy else num(z,'FCFF')
            check(cf,test);fc.append(cf)
            annual.append([k,name,2026+t,num(z,'收入'),num(z,'核心EBIT' if buy else 'EBIT'),num(z,'NOPAT'),d,num(z,'资本支出'),wc,cf,cf/(1+r)**t])
        q4=num(data,'四季度FCFF')
        bridge=num(data,'净调整')
        def dcf(w=r,gr=g,fc=fc.copy(),n=num(z,'NOPAT'),ret=roic,q4=q4,bridge=bridge,size=size):
            term=n*(1+gr)*(1-gr/ret)/(w-gr)/(1+w)**5
            pv=sum(f/(1+w)**t for t,f in enumerate(fc,1))
            ev=(pv+term+q4*16/92)/(1+w)**stub
            return (ev+bridge)/size,ev,pv,term
        p,ev,pv,tv=dcf()
        check(num(data,'经营EV'),ev);check(num(data,'归母股权'),p*size)
        values[k,name]=p;op[k,name]=dcf;series[k,name]=years
        if __name__=='__main__': print(k,name, [round(i,4) for i in (p,ev,pv,tv,ev+bridge,bridge,q4)], 'rates',r,g,roic)
save('Annual cash flows','Issuer|Case|FY|Sales|EBIT|NOPAT|D&A|Capex|Increase in operating WC and cash|FCFF|PV at 2026 year end',annual)
a=values['GigaDevice','Base'];b=values['Giantec','Base']
hist=read('复核/历史行情核对')
save('Price history','Date|Giantec close|Giantec volume shares|Giantec turnover RMB|GigaDevice close|GigaDevice volume shares|GigaDevice turnover RMB',[[z['日期'],z['聚辰收盘'],int(z['聚辰成交量手'])*100,z['聚辰金额元'],z['兆易收盘'],int(z['兆易成交量手'])*100,z['兆易金额元']] for z in hist])
for k in ['聚辰','兆易']:
    for n in (1,20,30,60,120):
        window=hist[-n:]
        avg=sum(float(z[k+'金额元']) for z in window)/sum(float(z[k+'成交量手'])*100 for z in window)
        check(avg,float(get(read('复核/市场溢价比较'),公司={"聚辰":"聚辰股份","兆易":"兆易创新"}[k],交易日数=n)['成交金额除成交股数']))
        if __name__=='__main__': print(k,n,avg,.8*avg,Q/avg-1)
check(float(hist[-1]['聚辰收盘']),F);check(float(hist[-1]['兆易收盘']),I)
S={row['情景']:num(row,'净协同') for row in read('04/净协同')}
fee=-S['未证收益置零计成本']
M=[x*6.7066 for x in (688.5,726.7,793.9,923.,923.)]
pvM=sum(v/1.1**(i+1+stub) for i,v in enumerate(M))
check(pvM,S['整篮子提前上界']*11)
check(pvM*.25*.3+2*(S['仅削外部开支']+fee)-fee,S['极有利全新增'])
check(pvM*.10*.2*(1-.5/1.1)+S['仅削外部开支'],S['机会各半'])
def deal(s=0,bid=Q,mix=c,av=a,bv=b,issue=I):
    C=mix*bid*T;x=(1-mix)*bid*T/issue
    hurdle=C+x*av-bv*T
    post=A*av+bv*T+s-C
    p=post/(A+x); target=(C+x*p)/T
    npv=A*(p-av)
    cap=(bv+s/T)/(mix+(1-mix)*av/issue)
    check(npv+T*(target-bv),s);check((s-hurdle)*A/(A+x),npv)
    return [C,x,hurdle,post,p,target,npv,cap]
tests=read('04/交易检验')
assert len(tests)==720
for row in tests:
    s=num(row,'净协同')
    C,x,req,v,p,t,h,cap=deal(s,Q,float(row['现金比例']),float(row['兆易每股']),float(row['聚辰每股']))
    for u,y in [(req,num(row,'所需净协同')),(p,float(row['合并后每股'])),(t,float(row['卖方每股所得'])),(h,num(row,'买方原股东NPV')),(cap,float(row['买方名义上限']))]:check(u,y)
sc={'No cost or benefit':'零协同零成本','Costs only':'未证收益置零计成本','Overlap only':'仅削外部开支','Timing only':'全部提前','Mixed':'机会各半','Mixed delayed':'机会各半收购晚一年','Lost access':'只有合作保住渠道','Stretch':'极有利全新增'}
table=[]
for name,av,bv in [('Base',a,b),('High target',a,values['Giantec','Upside']),('Both high',values['GigaDevice','Upside'],values['Giantec','Upside']),('Market',I,F),('Market target',a,F)]:
    for m in [0,.5,1]:
        for sid,idx in sc.items():
            d=deal(S[idx],mix=m,av=av,bv=bv)
            table.append([name,sid,m,av,bv,S[idx]]+d)
            if __name__=='__main__' and m==.5 and (name=='Base' or sid in ['Stretch','Costs only']):print(name,sid,[round(v,4) for v in d])
save('Transaction cases','Valuation|Synergy|Cash fraction|Buyer price|Target price|Net synergies|Cash paid|New shares|Required net synergy|Post-payment equity|Post-deal price|Seller proceeds per share|Old shareholder NPV|Buyer price ceiling',table)
liq=14550.23502646
reserve=12480.23436486/9
def ceiling(months):return (liq-reserve*months-fee)/(Q*T)
def floors(m):
    _,x,r,_,_,u,_,_=deal(0,mix=m)
    return r,(F-u)*T*(A+x)/x if x else float('-inf')
best=(F/Q-a/I)/(1-a/I)
check(max(floors(best)),(F-b)*T)
points=sorted(set([i/1000 for i in range(1000)]+[best,ceiling(3),ceiling(6)]))
save('Participation tests','Cash fraction|Buyer needs|Seller needs at 81|Minimum nonnegative net synergy|Surplus after three months|Surplus after six months',[[m,*floors(m),max(0,*floors(m)),(ceiling(3)-m)*Q*T,(ceiling(6)-m)*Q*T] for m in points])
if __name__=='__main__':
    print('cash',[(m,round(ceiling(m),7),(ceiling(m)-.5)*Q*T,ceiling(m)*Q/.5) for m in (0,3,6)])
    print('floors',[(m,floors(m)) for m in (best,ceiling(6),.5)])
    print('Stock leg',deal()[1]*a,deal()[1]/T,deal()[1]/(A+deal()[1]),(a*A+b*T-fee),deal()[2]/T+b)
    for k in ['GigaDevice','Giantec']:
        fn=op[k,'Base']; lo=.026; hi=.30
        for _ in range(70):
            mid=(lo+hi)/2
            if fn(mid)[0]>(I if k=='GigaDevice' else F):lo=mid
            else:hi=mid
        print('reverse rate',k,lo)
        for r in (.09,.10,.11,.12,.13,.14,.15):print(k,r,[round(fn(r,g)[0],2) for g in (.015,.025,.035)])
    for idx in ['未证收益置零计成本','机会各半','极有利全新增']:
        print('min target',idx,b+(deal()[2]-S[idx])/T)
    print('sales multiples',Q*T/1341.0943,Q*T/1221.28364,7200.3186/(3136.9142-259.6701),1700/447.6987)
    print('RMB m. 720 transaction rows and 30 annual cash flows passed.')

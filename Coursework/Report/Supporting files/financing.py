"""Recalculate slide 24 and page 15. Money in RMB millions, share counts in millions.
Run with uv run --no-project python financing.py next to Transaction cases.csv.
Financing is an availability test only. A fair-value draw adds equal cash and debt.
"""
import csv, math
from pathlib import Path
folder=Path(__file__).resolve().parent
A,T,F,Q,I=703.971427,159.653694,81.,97.20,221.32
K=14550.23502646-12480.23436486*6/9-71.26890111
L=1200.  # illustrative, uncommitted
COST=71.26890111
SALES=20212.82049643
def funds(scenario):
    return K+(COST if scenario=='No cost or benefit' else 0)
def row(c,a,b,s,budget=K):
    cash=c*Q*T
    x=(1-c)*Q*T/I
    # Allocate total value using the pre-deal price of the shares offered.
    npv=(s+b*T-cash-x*a)*A/(A+x)
    seller=b+(s-npv)/T
    assert abs((cash+x*(a+npv/A))/T-seller)<1e-8
    short=max(0,cash-budget)
    can=(npv>=-1e-7 and seller>=F-1e-8)
    return [c,cash,x,npv,seller,budget-cash,short,can,can and short<1e-7,can and short<=L+1e-7]
def bounds(a,b,s):
    # At the seller floor, buyer NPV equals the surplus after providing F to sellers.
    p=a+(s-(F-b)*T)/A
    low=0. if row(0,a,b,s)[4]>=F else (F/Q-p/I)/(1-p/I)
    if row(1,a,b,s)[3]>=0:high=1.
    elif row(0,a,b,s)[3]<0:high=-1.
    else:high=((b+s/T)/Q-a/I)/(1-a/I)
    assert 0<=low<=1 and (low==0 or abs(row(low,a,b,s)[4]-F)<1e-8)
    if 0<high<1:assert abs(row(high,a,b,s)[3])<1e-7
    return low,high
def save(stem,headers,rows):
    with (folder/(stem+'.csv')).open('w',encoding='utf-8-sig',newline='') as file:
        w=csv.writer(file)
        w.writerow(headers.split('|'));w.writerows(rows)
def run():
    data={}
    with (folder/'Transaction cases.csv').open(encoding='utf-8-sig') as file:
        for z in csv.DictReader(file):
            case=(z['Valuation'],z['Synergy'])
            params=tuple(map(float,(z['Buyer price'],z['Target price'],z['Net synergies'])))
            assert data.setdefault(case,params)==params
            r=row(float(z['Cash fraction']),*params,budget=funds(case[1]))
            assert abs(r[3]-float(z['Old shareholder NPV']))<1e-6
            assert abs(r[4]-float(z['Seller proceeds per share']))<1e-6
    assert len(data)==40
    grid=[];limits=[]
    for case,params in data.items():
        budget=funds(case[1])
        lo,hi=bounds(*params)
        assert lo>min(hi,budget/(Q*T))
        limits.append([*case,lo,hi if hi>=0 else 'None',budget/(Q*T),max(0,lo*Q*T-budget) if lo<=hi else 'Infeasible',lo<=min(hi,(budget+L)/(Q*T))])
        for i in range(101):
            r=row(i/100,*params,budget=budget)
            assert r[-3]==(lo<=i/100<=hi)
            grid.append([*case,*r])
    assert len(grid)==4040 and not any(r[-2] for r in grid)
    headers='Cash fraction|Cash consideration|New shares|Buyer NPV|Seller RMB per share|Internal surplus|Required external funding|Both value tests|All tests internal funds|All tests with assumed 1200 facility'
    save('Financing grid','Valuation|Synergy|'+headers,grid)
    save('Cash share bounds','Valuation|Synergy|Seller minimum|Buyer maximum|Internal cash ceiling|Minimum external funds if values compatible|Feasible with assumed 1200 facility',limits)
    par=data['High target','Stretch']
    lo,hi=bounds(*par)
    points=[('Internal limit',K/(Q*T)),('Seller minimum',lo),('Illustrative 47%',.47),('Facility limit',(K+L)/(Q*T)),('Half cash',.5)]
    result=[]
    for label,c in points:
        r=row(c,*par);gap=r[6];draw=min(L,gap)
        result.append([label,*r,draw,L-draw,gap-draw,.04*draw])
        print(label, '%.6f%%'%(c*100),'buyer %.3f seller %.5f gap %.3f'%(r[3],r[4],gap))
    save('High target stretch','High target with stretch orders|'+headers+'|Draw on assumed line|Undrawn capacity|Uncovered gap|Annual pretax interest on draw at 4%',result)
    assert sorted((u,v,m) for u,v,m,*rest in grid if rest[-1])==[('High target','Stretch',.47),('Market target','Stretch',.47)]
    assert sum((r[7]>=-1e-7)!=(r[3]<=K+1e-7) for r in grid)==5
    a,b,s=par
    sensitivity=[]
    for label,c in points:
        cash=c*Q*T
        x=(1-c)*Q*T/I
        buyer=cash+x*a-b*T
        seller=(F*T-cash)*(A+x)/x-(A*a+b*T-cash)
        joint=max(buyer,seller)
        target=(joint+COST-46.95775818)/(.30*SALES)
        for z in (1.,.80,.75):
            net=s-(1-z)*1515.96153723
            r=row(c,a,b,net)
            assert r[-3]==(net>=joint-1e-6)
            low,high=bounds(a,b,net)
            sensitivity.append([label,z,z*.25,buyer,seller,joint,target,net,*r,low,min(high,(K+L)/(Q*T))])
    save('Order sensitivity','High target|Stretch order realization|Global basket share|Buyer break-even S|Seller floor S|Joint minimum S|Required basket share|Net synergy|'+headers+'|Seller minimum cash mix|Lower of funding and buyer caps with assumed facility',sensitivity)
    assert round(sensitivity[6][6]*100,3)==19.364
    assert round(sensitivity[8][12],3)==80.988 and not sensitivity[8][-3]
    assert math.isclose(sensitivity[8][-2],.470402554705,abs_tol=1e-10)
    trial=row(.4705,a,b,sensitivity[8][7])
    assert trial[-1] and round(trial[4],3)==81.003
    assert math.isclose(result[1][7],1077.03719,abs_tol=.001)
    assert math.isclose(result[2][7],1134.80947,abs_tol=.001)
    assert round(result[2][5],2)==81.11 and round(result[2][-1],2)==45.39
    print('0/4040 with internal funding. No continuous interval in any of 40 valuation and synergy combinations.')
    print('Passing integer mixes under hypothetical facility',[(u,v,round(m*100)) for u,v,m,*rest in grid if rest[-1]])
    print('The credit line is illustrative. Reprice fees and debt service separately.')
if __name__=='__main__':run()

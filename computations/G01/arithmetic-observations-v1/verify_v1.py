"""v1 finite checks. Stdlib only. Does not import project code or write files."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, isqrt, prod, gcd
from array import array
from pathlib import Path
import json


def check(condition, witness):
    if not condition:
        raise AssertionError(witness)


def differences(values):
    row = list(values)
    result = []
    while row:
        result.append(row[0])
        row = [y - x for x, y in zip(row, row[1:])]
    return result


def grid_checks():
    total = top = 0
    for s, t in product(range(1, 8), repeat=2):
        for i, j in product(range(1, s + 1), range(1, t + 1)):
            coeff = Q((-1)**(i+j), comb(s, i) * comb(t, j))
            data = []
            for k in range(s+1):
                row = []
                for l in range(t+1):
                    a = prod(1 - Q(k,h) for h in range(1,s+1) if h != i)
                    c = prod(1 - Q(l,h) for h in range(1,t+1) if h != j)
                    value = a*c*(1-Q(k,i)-Q(l,j))
                    check(value + coeff*((k,l) == (i,j)) == int(k == l == 0),
                          (s,t,i,j,k,l))
                    row.append(value)
                    total += 1
                data.append(differences(row))
            # The only binomial basis term of degree s+t must vanish.
            check(differences([v[t] for v in data])[s] == 0, (s,t,i,j))
            top += 1
        for a,b in product(range(s+1), range(t+1)):
            moment = sum((-1)**(k+l)*comb(s,k)*comb(t,l)*comb(k,a)*comb(l,b)
                         for k in range(s+1) for l in range(t+1))
            check(moment == ((a,b) == (s,t)) * (-1)**(s+t), (s,t,a,b))
    print("grid", total, "top differences", top, "PASS")


def kernel_checks():
    cols = [(1,0,0,0), (1,1,0,0), (1,0,1,0), (1,0,0,1), (1,1,1,1)]
    def image(v):
        return tuple(sum(a*b for a,b in zip(v,row)) for row in zip(*cols))
    check(image((2,-1,-1,-1,1)) == (0,)*4, "integer kernel")
    check(len({image(v) for v in product((0,1), repeat=5)}) == 32, "capacity")
    print("capacity 32 distinct subset images, nonzero integer kernel PASS")


def cube_check():
    source = Path(__file__).resolve().parents[1] / 'four-layer-1215' / 'cube.json'
    obj = json.loads(source.read_text(encoding="utf-8-sig"))
    N,B,D = (obj[x] for x in ("N","B","D"))
    check(len(set(obj["left"]+obj["right"])) == 16, "distinct")
    def trial(n):
        f = []
        p = 2
        while p*p <= n:
            while n%p == 0:
                f.append(p)
                n //= p
            p += 1
        return tuple(f + ([n] if n>1 else []))
    def measure(group):
        H, J, C = Counter(), Counter(), Counter()
        for x in group:
            a,b = trial(x), trial(N-x)
            check(2*N<=5*x and 2*x<N and len(set(a+b)) == len(a+b)
                  and min(a+b)>B and len(a) in (1,3) and len(b) in (1,3), x)
            for f,g in ((a,b),(b,a)):
                S = tuple((side,p) for side,F in enumerate((f,g)) for p in F if p<=D)
                H[len(f), tuple(p for p in f if p<=D)] += 1
                C[len(f),len(g)] += 1
                for mask in range(1<<len(S)):
                    J[tuple(v for j,v in enumerate(S) if (mask>>j)&1)] += 1
        return H,J,C
    h0,j0,c0 = measure(obj["left"])
    h1,j1,c1 = measure(obj["right"])
    diff = {u:j1[u]-j0[u] for u in set(j0)|set(j1) if j1[u]!=j0[u]}
    check(h0==h1 and len(diff)==2 and all(len(u)==4 and d==1 for u,d in diff.items()),diff)
    check(c0[1,1]==0 and c1[1,1]==2,(c0,c1))
    check(sum(len(u)<=3 for u in j0)==29,"three-way marginals")
    print("cube",N,"H equal, 29 matching low coordinates, two fourth-order changes PASS")


def floor_root(x,d):
    lo,hi = 0, x+1
    while hi-lo>1:
        mid=(lo+hi)//2
        if mid**d<=x:
            lo=mid
        else:
            hi=mid
    return lo


def check_range():
    cases = [(33614,6), (200006,8), (200010,8), (815560,10), (815554,34)]
    limit = max(n for n,_ in cases)
    sp = array('I', range(limit+1))
    for i in range(2,isqrt(limit)+1):
        if sp[i]==i:
            for j in range(i*i,limit+1,i):
                if sp[j]==j:
                    sp[j]=i

    def factors(n):
        out=[]
        while n>1:
            out.append(sp[n])
            n //= sp[n]
        return tuple(out)

    def moments(r):
        return [(i,k-i) for k in range(r+1) for i in range(k+1)]

    def recover(N,D,r,H,J):
        # Only the two supplied side histograms and aggregate binomial moments.
        # Feature products never receive the unknown joint degrees as input.
        found=set()
        nonprime=0
        for side,hist in enumerate(H):
            for (omega,S),count in hist.items():
                nonprime += count*(omega>1)
                if omega==len(S):
                    check(count==1, ("unique identifier",S))
                    found.add(prod(S) if side==0 else N-prod(S))
        known=0
        for x in found:
            a,b=factors(x),factors(N-x)
            nonprime -= (len(a)>1)+(len(b)>1)
            known += len(a)==len(b)==1
            k,l = (sum(p<=D for p in f) for f in (a,b))
            for i,j in moments(r):
                J[i,j] -= comb(k,i)*comb(l,j)
        if r==1:
            return known+J[0,0]-nonprime
        # Newton coefficients for a(k)=1-k/2, b(k)=k*a(k) on 0,1,2.
        a,b=[2,-1,0],[0,1,-2]
        scaled=0
        for (i,j),v in J.items():
            if i>2 or j>2:
                check(v==0,(N,D,r,i,j))
                continue
            c=a[i]*a[j]
            if r>=3:
                c-=a[i]*b[j]+b[i]*a[j]
            if r>=4:
                c+=b[i]*b[j]
            scaled+=c*v
        return known+Q(scaled,4)

    count=0
    for N,B in cases:
        check(B**5<N<B**6 or B**3<N<B**4, (N,B))
        # Floor of each real threshold gives the same visible primes.
        Ds = (N//(2*B**2), isqrt(N//B), isqrt(N//(2*B)), floor_root(N,3))
        rows=[]
        for x in range(3,N-1,2):
            y=N-x
            if min(sp[x],sp[y])<=B:
                continue
            a,b=factors(x),factors(y)
            if len(a)%2 and len(b)%2:
                rows.append((x,a,b))
        five = sum(5 in (len(a),len(b)) for x,a,b in rows)
        if N==200006:
            check(five==0, "negative control")
        elif B**5<N:
            check(five>0,(N,"no five-factor examples"))
        for mode in range(3):
            chosen = [(x,a,b) for x,a,b in rows if mode==0
                      or (mode==1 and min(x,N-x)%7 in (0,1,4))
                      or (mode==2 and x%5==2)]
            G = sum(len(a)==len(b)==1 for x,a,b in chosen)
            for r,D in enumerate(Ds,1):
                H=(Counter(),Counter())
                J=Counter()
                units=moments(r)
                for x,a,b in chosen:
                    s,t=(tuple(p for p in f if p<=D) for f in (a,b))
                    H[0][len(a),s]+=1
                    H[1][len(b),t]+=1
                    for i,j in units:
                        J[i,j]+=comb(len(s),i)*comb(len(t),j)
                result=recover(N,D,r,H,J)
                check(result==G,(N,B,mode,r,D,result,G))
                count+=1
        print("N",N,"B",B,"ordered",len(rows),"touch five",five,
              "shared",sum(gcd(x,N)>1 for x,a,b in rows),
              "diagonal",sum(x+x==N for x,a,b in rows),"PASS")
    print("exact recovery tests",count,"PASS")


if __name__=="__main__":
    grid_checks()
    kernel_checks()
    cube_check()
    check_range()

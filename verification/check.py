"""Independent exhaustive and level computations for a small triangle."""
from fractions import Fraction
from itertools import combinations

def formula(n):
    values=[]
    for h in range(3, 3*n+4):
        a,b,c = [(h+i)//3 for i in range(3)]
        s=min(n,(h-3)//2)
        count=sum(0 <= s-i-j < c for i in range(a) for j in range(b))
        values.append(Fraction(h, 3*count))
    return min(values)

def exhaustive(n):
    points=[(i,j,n-i-j) for i in range(n+1) for j in range(n-i+1)]
    edges=[(1<<i)|(1<<j) for i,j in combinations(range(len(points)),2)
           if sum(abs(x-y) for x,y in zip(points[i],points[j]))==2]
    return 1-max(Fraction(sum((mask&e)==e for e in edges),3*mask.bit_count())
                 for mask in range(1, 1<<len(points)))

for n in range(1,5):
    f=formula(n)
    assert f==exhaustive(n)
    assert Fraction(1,n+1)<=f<=Fraction(2,n+2)
    print(n, "failure", f)

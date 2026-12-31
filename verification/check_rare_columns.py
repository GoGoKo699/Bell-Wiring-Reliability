from math import factorial,prod
def parts(n,cap):
    if not n:
        yield ()
    for k in range(1,min(n,cap)+1):
        for t in parts(n-k,k):
            yield (k,)+t
for n in range(2,14):
    total=0
    for r in parts(n,n):
        c=[sum(i>j for i in r) for j in range(r[0])]
        boxes=[(i,j) for i,v in enumerate(r) for j in range(v)]
        h=prod(r[i]-j+c[j]-i-1 for i,j in boxes)
        total+=(factorial(n)//h)**2
        assert 2*sum(j-i for i,j in boxes)==sum(v*v for v in r)-sum(v*v for v in c)
    assert total==factorial(n)
print("Plancherel normalization and content sign passed through n=13")

"""Compare the actual permutation-vector Gram matrix with clipped amplitudes."""
import itertools
from math import factorial
import numpy as np


def gram(n,d):
    words = list(itertools.product(range(d),repeat=n))
    pos = {x:i for i,x in enumerate(words)}
    basis = np.eye(d**n)
    rows = []
    for perm in itertools.permutations(range(n)):
        order = [pos[tuple(x[i] for i in perm)] for x in words]
        rows.append(basis[order].reshape(-1)/np.sqrt(d**n))
    v = np.array(rows)
    return v@v.T


def check(n,d,a):
    G = gram(n,d)
    R,U = np.linalg.eigh(G)
    exact = factorial(d)/factorial(d-n)/d**n
    assert abs(R[0]-exact) < 1e-10
    if n == 3:
        assert np.allclose(R, np.array([2,8,8,8,8,20])/9)
        assert abs(exact**2 - R[0]) > .1
    l,r = 0.,max(R)
    for _ in range(90):
        t = (l+r)/2
        if np.minimum(R,t).mean() < a:
            l = t
        else:
            r = t
    x = np.sqrt(np.minimum(R,t))
    # Success Kraus on a square-root realization of G.
    V = (U*np.sqrt(R))@U.T
    K = (U*(x/np.sqrt(R)))@U.T
    assert np.linalg.eigvalsh(np.eye(len(G))-K.T@K).min() > -1e-10
    outcomes = (K@V)**2
    assert np.allclose(outcomes.sum(axis=0),a,atol=1e-10,rtol=0)
    e = 1-outcomes.diagonal()/a
    assert np.max(abs(e-x.var()/a)) < 1e-10
    print(n,d,a,round(e.mean(),10))
    return e.mean()


if __name__ == "__main__":
    assert abs(check(3,3,.6)-.0284403726938) < 1e-10
    assert abs(check(3,3,.2)) < 1e-10
    check(4,4,.7)

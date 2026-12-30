"""Independent finite path checks on the rotor and rational fibers."""
from itertools import product
from fractions import Fraction as F
from cmath import exp,pi

def path(word,p,q,start=0):
    shift, area = 0,0
    for x in word:
        if abs(x)==1:
            shift += x
        elif abs(x)==2:
            area += (x//2)*shift
    return shift, exp(2j*pi*(F(p*area,q)+start*shift))

N=3
words=list(product(range(-2,3),repeat=N))
for p,q in [(1,2),(1,3),(2,5)]:
    grid=2*N+1
    paths=[path(w,p,q) for w in words]
    def direct_fiber(w,start):
        state={r:1/q**0.5 for r in range(q)}
        for step in w:
            if abs(step)==1:
                state={r:z*exp(2j*pi*step*(start+r/q)) for r,z in state.items()}
            if abs(step)==2:
                state={(r-p*(step//2))%q:z for r,z in state.items()}
        return [state[r] for r in range(q)]
    fibers=[[direct_fiber(w,i/grid) for i in range(grid)] for w in words]
    for j,(a,u) in enumerate(paths):
        for l,(b,v) in enumerate(paths):
            exact = u.conjugate()*v if a==b else 0
            mix = sum(x.conjugate()*y for X,Y in zip(fibers[j],fibers[l])
                      for x,y in zip(X,Y))/grid
            assert abs(exact-mix)<1e-11
print("PASS every pair of length-three histories at three resonances")

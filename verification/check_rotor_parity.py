"""Independent finite path checks for the rotor parity witness."""
from cmath import exp, pi
from itertools import product
from math import comb

def check():
    for r in (1,2,3,5):
        omega = exp(1j*pi/(r*r))
        for a,b in product((0,1),repeat=2):
            k,phase = 0,1
            for action in [a]*r+["wait"]*r+[-a]*r+["inverse"]*r:
                if action=="wait": phase *= omega**(b*k)
                elif action=="inverse": phase *= omega**(-b*k)
                else: k+=action
            assert k==0 and abs(phase-(-1)**(a*b))<1e-12
        for n in range(1,10):
            plus,minus = {},{}
            for bits in product((0,1),repeat=n):
                k = sum(bits)
                w = 1
                for _ in range(r*r):
                    w *= omega**k
                for sign,table in [(1,plus),((-1)**k,minus)]:
                    p,q=table.get(k,(0,0))
                    table[k]=(p+sign,q+sign*w)
            val=sum(minus[k][0]*plus[k][1]+minus[k][1].conjugate()*plus[k][0]
                    for k in plus)/(2*4**n)
            assert abs(val-comb(2*n,n)/4**n)<1e-12
    assert comb(8,4)/2**4>2
    print("Rotor loops and parity witness passed for four angles and 36 finite cases.")

if __name__=="__main__":
    check()

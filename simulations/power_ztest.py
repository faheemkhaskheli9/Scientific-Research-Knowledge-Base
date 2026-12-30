from math import sqrt,isfinite
from random import Random
def power(n, mu, trials=10000, seed=42):
    if type(n) is not int or n<1 or type(trials) is not int or trials<1 or not isfinite(mu):
        raise ValueError("invalid input")
    rng=Random(seed)
    # Standardized sample means are exactly N(mu*sqrt(n),1) in this model.
    return sum(abs(rng.gauss(mu*sqrt(n),1))>1.95996398454 for _ in range(trials))/trials
if __name__=="__main__":
    a,b,c=power(25,0),power(25,.3),power(100,.3)
    assert .035<a<.065 and a<b<c
    print("n,mu,rejection_rate")
    print(f"25,0,{a}")
    print(f"25,0.3,{b}")
    print(f"100,0.3,{c}")

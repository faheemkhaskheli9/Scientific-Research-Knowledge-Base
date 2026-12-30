from random import Random
from statistics import mean
def trial(n=1000, seed=42):
    if n < 2 or n % 2: raise ValueError("n must be even and >=2")
    rng=Random(seed)
    assignment=[0]*(n//2)+[1]*(n//2)
    rng.shuffle(assignment)
    outcomes=[rng.gauss(0,1)+0.5*a for a in assignment]
    return mean(y for a,y in zip(assignment,outcomes) if a)-mean(y for a,y in zip(assignment,outcomes) if not a)
if __name__ == "__main__":
    assert abs(trial()-0.5) < 0.2
    assert trial()==trial()
    print("synthetic estimated treatment effect", trial())

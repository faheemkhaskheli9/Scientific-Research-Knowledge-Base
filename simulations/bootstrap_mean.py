from random import Random
from statistics import mean
def interval(data, n=2000, seed=42):
    if not data or n<100: raise ValueError("need data and >=100 draws")
    r=Random(seed)
    means=sorted(mean(r.choices(data,k=len(data))) for _ in range(n))
    return means[int(.025*n)], means[min(n-1,int(.975*n))]
if __name__=="__main__":
    assert interval([3]*10)==(3,3)
    print("illustrative percentile bootstrap", interval([1,2,3,4,5]))

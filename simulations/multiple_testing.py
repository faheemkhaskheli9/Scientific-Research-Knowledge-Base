from random import Random
def simulate(repeats=10000, tests=20, alpha=0.05, seed=42):
    if repeats<1 or tests<1 or not 0<alpha<1: raise ValueError("invalid arguments")
    r=Random(seed)
    return sum(min(r.random() for _ in range(tests))<alpha for _ in range(repeats))/repeats
if __name__ == "__main__":
    expected=1-0.95**20
    observed=simulate()
    assert abs(expected-observed)<0.03
    print("simulated vs theoretical familywise error", observed, expected)

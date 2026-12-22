import random
from fractions import Fraction
rng = random.Random(20014)
for _ in range(5000):
    B = Fraction(rng.randint(1000, 20000), 1); p1 = Fraction(rng.randint(10, 60), 1); p0 = p1 + Fraction(rng.randint(10, 200), 1)
    assert B / p1 - B / p0 == (B * (p0 - p1)) / (p0 * p1) > 0
    N = Fraction(rng.randint(100, 5000), 1); e1 = Fraction(rng.randint(1, 15), 100); e0 = e1 + Fraction(rng.randint(1, 25), 100)
    assert N * e0 - N * e1 == N * (e0 - e1) > 0
assert Fraction(6000, 25) - Fraction(6000, 150) == 200
print("HLTH-20014 VERIFY_ALL_PASS (5000 trials)")

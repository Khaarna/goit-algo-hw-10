# Task 1: Coin Change - Greedy vs Dynamic Programming

Coin set: `[50, 25, 10, 5, 2, 1]`

## Results

| Amount  | Greedy result                          | Greedy time | DP time    |
|---------|----------------------------------------|-------------|------------|
| 113     | `{50: 2, 10: 1, 2: 1, 1: 1}`           | 0.000000s   | 0.000024s  |
| 1 137   | `{50: 22, 25: 1, 10: 1, 2: 1}`         | 0.000000s   | 0.000283s  |
| 9 999   | `{50: 199, 25: 1, 10: 2, 2: 2}`        | 0.000000s   | 0.002800s  |
| 99 997  | `{50: 1999, 25: 1, 10: 2, 2: 1}`       | 0.000000s   | 0.029936s  |

Both algorithms return identical results for this coin set.

## Conclusions

The greedy algorithm is much faster in practice. It runs in O(n) time (where n is the number of coin denominations), so it doesn't matter how large the amount is - it always finishes almost instantly. The idea is simple: always pick the biggest coin that fits, then repeat.

The dynamic programming approach is slower - O(amount × n) time and O(amount) memory. For amount 99 997 it already takes ~0.03s, and it would keep growing linearly with the amount. The advantage is that it's guaranteed to find the minimum number of coins for any coin set, even if the greedy approach would give a wrong answer.

For the standard coin set `[50, 25, 10, 5, 2, 1]` both algorithms give the same result. But if the coin set were something like `[1, 3, 4]` and the amount were 6, greedy would give `4+1+1 = 3 coins` while DP would correctly find `3+3 = 2 coins`.

So in a real cash register with standard coins, greedy is the better choice because it's fast and correct. DP would only be necessary if the coin denominations were non-standard.

---

# Task 2: Monte Carlo Integration

Function: `f(x) = x²`, integrated from `0` to `2` using 100 000 random points.

## Results

| Method      | Result     |
|-------------|------------|
| Monte Carlo | 2.661028   |
| SciPy quad  | 2.666667   |
| Analytical  | 2.666667   |

Difference between Monte Carlo and analytical: **0.005639**

## Conclusions

The Monte Carlo method gives a good approximation of the integral. With 100 000 random points the result was 2.661028, which is very close to the exact value of 2.666667 - a difference of less than 0.006 (about 0.2% error).

The method works by generating random x values in the interval [a, b] and estimating the integral as `(b - a) * mean(f(x))`. The more points we use, the more accurate the result gets. This is the main downside compared to analytical or numerical methods like `quad` - you need a lot of points to get high precision, and the result is slightly different each run (unless a random seed is fixed).

For this function `x²` the analytical result is exact: the antiderivative is `x³/3`, so the integral from 0 to 2 is `8/3 ≈ 2.6667`. Both `quad` and the analytical formula confirm this, while Monte Carlo gets close but not exact.

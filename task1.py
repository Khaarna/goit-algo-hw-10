import timeit

COINS = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount: int) -> dict:
    result = {}
    for coin in COINS:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount -= coin * count
    return result


def find_min_coins(amount: int) -> dict:
    # dp[i] = minimum number of coins needed for amount i
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0
    # parent[i] = last coin used to reach amount i
    parent = [0] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in COINS:
            if coin <= i and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                parent[i] = coin

    # Reconstruct the coin counts from parent table
    result = {}
    while amount > 0:
        coin = parent[amount]
        result[coin] = result.get(coin, 0) + 1
        amount -= coin
    return result


def benchmark(amount: int, repeats: int = 100) -> None:
    t_greedy = timeit.timeit(lambda: find_coins_greedy(amount), number=repeats) / repeats
    t_dp = timeit.timeit(lambda: find_min_coins(amount), number=repeats) / repeats
    print(f"Amount: {amount}")
    print(f"  Greedy : {find_coins_greedy(amount)}  →  {t_greedy:.6f}s avg")
    print(f"  DP     : {find_min_coins(amount)}  →  {t_dp:.6f}s avg")
    print()


if __name__ == "__main__":
    for amount in [113, 1137, 9999, 99997]:
        benchmark(amount)

def maximum_profit(prices):
    """Return the maximum profit from one buy followed by one sell."""
    best_profit = 0

    if len(prices) == 0:
        return best_profit

    minimum_price = prices[0]

    for index in range(1, len(prices)):
        if prices[index] < minimum_price:
            minimum_price = prices[index]
            continue

        if prices[index] - minimum_price > best_profit:
            best_profit = prices[index] - minimum_price

    return best_profit


if __name__ == "__main__":
    print(maximum_profit([7, 1, 5, 3, 6, 4]))  # 5
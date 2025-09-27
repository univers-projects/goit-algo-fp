from __future__ import annotations
from typing import Dict, List, Tuple

FoodDict = Dict[str, Dict[str, int]]


def greedy_algorithm(items: FoodDict, budget: int) -> Tuple[List[str], int, int]:
    """
    Greedy approach: select items by descending (calories / cost) ratio
    without exceeding the budget. 0/1 selection (no repeats).
    Returns: (selected_names, total_calories, total_cost)
    """
    entries = []
    for name, info in items.items():
        cost = int(info["cost"])
        calories = int(info["calories"])
        if cost <= 0:
            continue
        ratio = calories / cost
        entries.append((name, cost, calories, ratio))

    entries.sort(key=lambda x: x[3], reverse=True)

    selected: List[str] = []
    total_cost = 0
    total_calories = 0

    for name, cost, calories, _ in entries:
        if total_cost + cost <= budget:
            selected.append(name)
            total_cost += cost
            total_calories += calories

    return selected, total_calories, total_cost


def dynamic_programming(items: FoodDict, budget: int) -> Tuple[List[str], int, int]:
    """
    Optimal solution via 0/1 knapsack dynamic programming.
    Each item can be taken at most once.

    Returns: (selected_names, total_calories, total_cost)
    """
    names: List[str] = []
    costs: List[int] = []
    calories: List[int] = []

    for name, info in items.items():
        names.append(name)
        costs.append(int(info["cost"]))
        calories.append(int(info["calories"]))

    n = len(names)
    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        cost_i = costs[i - 1]
        cal_i = calories[i - 1]
        for b in range(budget + 1):
            dp[i][b] = dp[i - 1][b]
            if cost_i <= b:
                dp[i][b] = max(dp[i][b], dp[i - 1][b - cost_i] + cal_i)

    selected: List[str] = []
    b = budget
    for i in range(n, 0, -1):
        if dp[i][b] != dp[i - 1][b]:
            selected.append(names[i - 1])
            b -= costs[i - 1]
    selected.reverse()

    total_calories = sum(items[name]["calories"] for name in selected)
    total_cost = sum(items[name]["cost"] for name in selected)

    return selected, total_calories, total_cost


if __name__ == "__main__":
    items = {
        "pizza": {"cost": 50, "calories": 300},
        "hamburger": {"cost": 40, "calories": 250},
        "hot-dog": {"cost": 30, "calories": 200},
        "pepsi": {"cost": 10, "calories": 100},
        "cola": {"cost": 15, "calories": 220},
        "potato": {"cost": 25, "calories": 350},
    }
    budget = 80

    g_sel, g_cal, g_cost = greedy_algorithm(items, budget)
    print("Greedy selection:", g_sel, "| calories:", g_cal, "| cost:", g_cost)

    d_sel, d_cal, d_cost = dynamic_programming(items, budget)
    print("DP optimal selection:", d_sel, "| calories:", d_cal, "| cost:", d_cost)

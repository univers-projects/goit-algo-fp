from __future__ import annotations
import argparse
import random
from collections import Counter
from typing import Dict, List
import matplotlib.pyplot as plt


def simulate_two_dice(number_of_trials: int, seed: int | None = None) -> Dict[int, int]:
    """
    Simulate rolling two fair six-sided dice number_of_trials times.
    Returns a dict {sum_value: count}.
    """
    if seed is not None:
        random.seed(seed)
    counts: Counter[int] = Counter()
    for _ in range(number_of_trials):
        s = random.randint(1, 6) + random.randint(1, 6)
        counts[s] += 1

    for k in range(2, 13):
        counts.setdefault(k, 0)
    return dict(counts)


def analytical_probabilities() -> Dict[int, float]:
    """
    Exact probabilities for the sum of two fair dice.
    """
    numerators = {2: 1, 3: 2, 4: 3, 5: 4, 6: 5, 7: 6,
                  8: 5, 9: 4, 10: 3, 11: 2, 12: 1}
    total = 36
    return {s: numerators[s] / total for s in range(2, 13)}


def to_probabilities(counts: Dict[int, int], total: int) -> Dict[int, float]:
    return {k: counts.get(k, 0) / total for k in range(2, 13)}


def print_table(mc_probs: Dict[int, float], mc_counts: Dict[int, int],
                analytical: Dict[int, float], total: int) -> None:
    """
    Pretty-print a table similar to the screenshot: Sum | Probability.
    Includes Monte Carlo %, analytical %, and absolute error.
    """
    print("\nSum | Monte Carlo (count/{} ) | Analytical | Abs. error (pp)".format(total))
    print("-" * 70)
    for s in range(2, 13):
        mc_p = mc_probs[s] * 100.0
        an_p = analytical[s] * 100.0
        err = abs(mc_p - an_p)
        count = mc_counts[s]
        print(f"{s:>3} | {mc_p:5.2f}% ({count}/{total}) | {an_p:5.2f}% | {err:5.2f}")


def plot_comparison(mc_probs: Dict[int, float], analytical: Dict[int, float]) -> None:
    """
    Single chart with bars for Monte Carlo vs Analytical.
    (No explicit colors or styles are set.)
    """
    sums: List[int] = list(range(2, 13))
    mc = [mc_probs[s] for s in sums]
    an = [analytical[s] for s in sums]

    positions = range(len(sums))
    width = 0.4

    plt.figure(figsize=(8, 5))
    plt.bar([p - width / 2 for p in positions], mc, width=width, label="Monte Carlo")
    plt.bar([p + width / 2 for p in positions], an, width=width, label="Analytical")
    plt.xticks(list(positions), [str(s) for s in sums])
    plt.ylabel("Probability")
    plt.xlabel("Sum of two dice")
    plt.title("Two Dice Sums: Monte Carlo vs Analytical")
    plt.legend()
    plt.tight_layout()
    plt.show()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Monte Carlo simulation of two dice sums with comparison to analytical probabilities."
    )
    parser.add_argument("--trials", type=int, default=100_000,
                        help="Number of simulated throws (default: 100000).")
    parser.add_argument("--seed", type=int, default=None,
                        help="Random seed for reproducibility (optional).")
    parser.add_argument("--plot", action="store_true",
                        help="Show a bar chart comparing Monte Carlo and analytical probabilities.")
    args = parser.parse_args()

    counts = simulate_two_dice(args.trials, seed=args.seed)
    mc_probs = to_probabilities(counts, args.trials)
    analytical = analytical_probabilities()

    print_table(mc_probs, counts, analytical, args.trials)

    if args.plot:
        plot_comparison(mc_probs, analytical)


if __name__ == "__main__":
    main()

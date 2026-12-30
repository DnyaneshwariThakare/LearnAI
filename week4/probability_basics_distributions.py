"""Week 4 | Probability basics and distributions

Run from D:\\Practice\\Python:
    python .\\week4\\probability_basics_distributions.py

Probability measures how likely an event is on a scale from 0 to 1.
A fair coin has two outcomes, heads and tails, each with probability 0.5.
Independent flips do not affect one another. The probability of getting
heads twice in a row is 0.5 * 0.5 = 0.25.

A distribution describes how probability is spread across possible values.
- Bernoulli describes one flip coded as 1 for heads and 0 for tails.
- Binomial describes the count of heads across a fixed number of independent
  flips with the same heads probability. For two fair flips, 0, 1, and 2
  heads have probabilities 0.25, 0.50, and 0.25. Both HT and TH give one head.
- Normal describes a continuous, bell-shaped distribution. The mean sets
  its center and the standard deviation sets its spread. Probabilities
  are areas over intervals.

Exercise: Simulate 1,000 fair flips and estimate P(heads) as heads / flips.
The law of large numbers says this proportion converges to 0.5 as the
number of independent flips grows. Individual checkpoints can fluctuate.

Study: https://statquest.org/video-index/
"""

from math import sqrt
from random import Random


def main():
    seed = 42
    number_of_flips = 1_000  # 1000
    probability_of_heads = 0.5
    checkpoints = (10, 50, 100, 250, 500, number_of_flips)
    rng = Random(seed)
    heads = 0

    print(f"Fair coin simulation | {number_of_flips:,} flips | seed {seed}")
    print(f"{'Flips':>6} {'Heads':>6} {'Proportion':>12} {'Gap from 0.5':>14}")

    for flips in range(1, number_of_flips + 1):
        # random() samples from [0, 1). The lower half represents heads.
        if rng.random() < probability_of_heads:
            heads += 1

        if flips in checkpoints:
            proportion = heads / flips
            gap = abs(proportion - probability_of_heads)
            print(f"{flips:6} {heads:6} {proportion:12.3f} {gap:14.3f}")

    # Use three standard errors as a practical tolerance for this run.
    standard_error = sqrt(
        probability_of_heads * (1 - probability_of_heads) / number_of_flips
    )
    tolerance = 3 * standard_error
    status = "PASS" if gap <= tolerance else "OUTSIDE TOLERANCE"
    print(f"\nFinal estimate: {heads}/{number_of_flips} = {proportion:.3f}")
    print(f"Validation: {status} (gap {gap:.3f}, tolerance {tolerance:.4f})")


if __name__ == "__main__":
    main()

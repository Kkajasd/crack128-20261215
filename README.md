# Crack 128 Big Numbers: Fastest Python Factorer

[![make.fun](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/Kkajasd/crack128-20261215/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/Kkajasd/crack128-20261215/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Factors up to 128 integers (2 to 2^62-1) into primes, least CPU time wins.
Entry for the make.fun bounty
[Crack 128 Big Numbers: Fastest Python Factorer](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb).

## How it works

`main.py` (Python 3.13, standard library only) reads the single
`/input/<id>.in` file and writes prime factors, non-decreasing with
multiplicity, one line per number to `/output/<id>.out`.

- Trial division by all primes below 1000 in one batch: a single
  `gcd(n, primorial)` finds every small factor at C speed instead of
  168 Python-level modulo operations per number.
- Exact square and cube checks (`isqrt`, float cube root verified in
  integers) so prime powers never reach rho.
- Deterministic Miller-Rabin for <2^64 (the seven known bases, with
  smaller proven base sets for smaller inputs), so strong pseudoprimes
  and Carmichael numbers are still factored.
- Pollard-Brent rho with batch gcd every 128 steps, the inner loop
  unrolled and the difference product reduced every four steps.
- Duplicate inputs are answered from a cache; output is written once.

## Run

The grader runs `python3 -P -s main.py` with `/input/<id>.in` present;
the program writes `/output/<id>.out`.

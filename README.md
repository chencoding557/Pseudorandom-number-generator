# Pseudorandom Dice Roll Simulator 

A Python simulation script that models repeated six-sided die rolls across multiple batches to observe empirical probability and compare experimental outcomes against theoretical probability.

Overview
This script uses Python's built-in `random.randint` module to simulate rolling a standard six-sided die (`1` through `6`) across **40 batches of 10 rolls each** (400 total trials). After each batch, it reports how many sixes were rolled, and upon completion, it calculates the overall experimental probability of rolling a `6`.

Key Features
* **Batched Simulation Loop:** Uses nested `for` loops to separate trials into 40 distinct batches of 10 rolls (`total pulls = 400`).
* **Per-Batch & Cumulative Tracking:** Tracks both batch-level occurrences (`count_sixes`) and overall frequency (`total_sixes`) across all trials.
* **Empirical Probability Calculation:** Computes the percentage chance of rolling a `6` (`(total_sixes / pulls) * 100`), demonstrating convergence toward the theoretical probability of ~16.67% ($1/6$).

How to Run
1. Ensure you have **Python 3** installed on your machine.
2. Save or rename the script with a `.py` extension (e.g., `prng_simulator.py`).
3. Run the script from your terminal:
   ```bash
   python prng_simulator.py

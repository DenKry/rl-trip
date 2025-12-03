# Detailed experimental results

This file contains the complete experimental results for all three algorithms across 25 constraint configurations. Each value represents mean ± standard deviation over 100 independent experiments with random starting cities.

## Table 1. Random selection results

| Price (€) | 3h | 5h | 10h | 25h | 100h |
|-----------|------------|------------|------------|-------------|-------------|
| 50 | 1.44±0.32 | 1.68±0.47 | 1.60±0.49 | 1.73±0.47 | 1.64±0.48 |
| 200 | 1.61±0.38 | 2.23±0.46 | 3.24±0.70 | 3.42±1.00 | 3.61±0.84 |
| 500 | 1.63±0.35 | 2.21±0.43 | 3.69±0.63 | 6.09±1.28 | 6.35±1.52 |
| 1000 | 1.67±0.33 | 2.34±0.39 | 3.69±0.58 | 7.64±1.03 | 10.91±1.70 |
| 10000 | 1.64±0.42 | 2.26±0.39 | 3.66±0.70 | 7.83±0.96 | 22.62±1.77 |

## Table 2. Greedy selection results

| Price (€) | 3h | 5h | 10h | 25h | 100h |
|-----------|------------|------------|------------|-------------|-------------|
| 50 | 1.54±0.38 | 1.84±0.44 | 1.78±0.57 | 1.80±0.51 | 1.83±0.46 |
| 200 | 1.77±0.42 | 2.89±0.35 | 4.44±0.57 | 4.79±0.90 | 4.88±0.78 |
| 500 | 1.76±0.49 | 2.91±0.33 | 4.63±0.11 | 8.07±0.90 | 7.92±0.90 |
| 1000 | 1.80±0.41 | 2.90±0.38 | 4.64±0.14 | 9.00±0.34 | 13.94±0.79 |
| 10000 | 1.80±0.48 | 2.80±0.43 | 4.60±0.14 | 8.99±0.32 | 33.27±0.68 |

## Table 3. Q-learning results

| Price (€) | 3h | 5h | 10h | 25h | 100h |
|-----------|------------|------------|------------|-------------|-------------|
| 50 | 1.55±0.38 | 1.81±0.40 | 1.69±0.48 | 1.94±0.50 | 1.79±0.55 |
| 200 | 1.91±0.38 | 2.51±0.38 | 3.95±0.77 | 4.86±1.06 | 5.25±1.18 |
| 500 | 1.98±0.35 | 2.73±0.40 | 4.20±0.45 | 8.24±1.14 | 9.81±1.73 |
| 1000 | 1.99±0.42 | 2.75±0.45 | 4.29±0.57 | 8.70±0.58 | 14.09±1.81 |
| 10000 | 2.01±0.24 | 2.84±0.46 | 4.65±0.73 | 9.18±0.83 | 29.71±1.41 |

## Key observations

### Performance under tight time constraints (3h)
Q-learning consistently outperforms greedy across all budget levels at 3-hour time limit, with the largest difference at high budgets (2.01 vs 1.80 at €10,000).

### Greedy algorithm cConsistency
The greedy algorithm shows remarkably low standard deviations at 10h configurations with budgets ≥€500 (around 0.11-0.14), indicating highly deterministic behavior.

### Resource-rich scenarios (100h/€10,000)
- Greedy: 33.27±0.68 (highest overall score)
- Q-learning: 29.71±1.41
- Random: 22.62±1.77

### Budget-constrained performance (100h/€500)
Q-learning excels with 9.81±1.73 compared to greedy's 7.92±0.90, demonstrating better learned resource balancing when budget is the limiting factor.

### Constrained scenarios
Performance differences diminish under severe constraints (3h or €50) where limited options reduce the impact of decision quality.

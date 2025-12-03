# Reinforcement Learning (for optimal trip planning)

A comparative study of three algorithms for finding the best route through European cities while maximising interest scores under time and budget constraints.

## Problem description

Given a network of European cities with interest scores and flight connections, the goal is to plan a trip that:
- Maximises the total interest score from visited cities
- Respects time and budget constraints
- Each city's score counts only on first visit

## Dataset

- **99 European cities** with interest scores (0.59-0.83)
- **2270 flight routes** with travel times and costs
- Top destinations: Paris (0.83), London (0.83), Rome (0.79)

## Algorithms

### 1. Random Selection
Baseline approach that randomly selects valid routes. No training required.

### 2. Greedy Algorithm
Selects the route to the highest-scoring unvisited city at each step. Simple but effective heuristic.

### 3. Q-Learning (Reinforcement Learning)
- Model-free RL algorithm learning optimal decisions through experience
- Uses derived features (remaining time/budget, scores) instead of city names for generalisation
- Training: 5000 episodes with epsilon-greedy exploration
- Parameters: learning rate α=0.1, discount factor γ=0.95

## Results

Evaluated across 25 constraint configurations (5 time limits × 5 budgets) with 100 experiments each.

| Algorithm | Mean Score | Improvement vs Random |
|-----------|------------|----------------------|
| Random | 4.26 | - |
| Greedy | 5.46 | +28.3% |
| Q-Learning | 5.38 | +26.3% |

**Key findings:**
- Greedy achieved highest overall performance
- Q-learning outperformed greedy under tight time constraints
- Q-learning generalises to changed datasets without retraining
- Both intelligent methods substantially beat random selection

[View detailed results by configuration](RESULTS.md)


## Installation

```bash
pip install -r requirements.txt
```

## Usage

Run experiments with all algorithms:
```bash
python main.py
```

Train Q-learning agent:
```bash
python train_rl.py
```

## Key takeaways

1. The greedy algorithm provides excellent performance through direct optimisation
2. Q-learning offers competitive results with generalisation capability
3. Both intelligent approaches significantly outperform random selection
4. Extended training would likely improve Q-learning further

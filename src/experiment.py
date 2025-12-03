
import numpy as np
from dataclasses import dataclass
from .data_loader import DataLoader
from .environment import TripEnvironment
from .agents.base_agent import BaseAgent


@dataclass
class ExperimentResult:
    mean: float
    std: float
    scores: list


class ExperimentRunner:   
    def __init__(self, data, n_experiments=100):
        self.data = data
        self.n_experiments = n_experiments
        
        self.time_hours = [3, 5, 10, 25, 100]
        self.prices = [50, 200, 500, 1000, 10000]
    
    def run_config(self, agent, max_time_hours, max_price):
        max_time_sec = max_time_hours * 3600
        scores = []
        cities = self.data.get_city_names()
        
        for _ in range(self.n_experiments):
            start = np.random.choice(cities)
            env = TripEnvironment(self.data, max_time_sec, max_price, start)
            score = agent.run_episode(env)
            scores.append(score)
        
        return ExperimentResult(
            mean=np.mean(scores),
            std=np.std(scores),
            scores=scores
        )
    
    def run_all(self, agent):
        results = {}
        total = len(self.time_hours) * len(self.prices)
        count = 0
        
        for time_h in self.time_hours:
            for price in self.prices:
                count += 1
                print(f"  [{count}/{total}] Time={time_h}h, Price={price}€")
                results[(time_h, price)] = self.run_config(agent, time_h, price)
        
        return results
    
    def print_table(self, name, results):
        print(f"Method: {name}")
        header = f"{'Price €':<12}"
        for t in self.time_hours:
            header += f"{t}h{'':<14}"
        print(header)
        print("-" * 70)
        
        for price in self.prices:
            row = f"{price:<12}"
            for time_h in self.time_hours:
                r = results[(time_h, price)]
                row += f"{r.mean:.4f}±{r.std:.4f}   "
            print(row)

import os
import numpy as np
from src.data_loader import DataLoader
from src.experiment import ExperimentRunner
from src.agents.random_agent import RandomAgent
from src.agents.greedy_agent import GreedyAgent
from src.agents.q_agent import QLearningAgent


def main():
    np.random.seed(326)

    data = DataLoader('data/cities.tsv', 'data/routes.tsv')
    print(f"Cities: {len(data.cities)}")
    print(f"Routes: {sum(len(r) for r in data.routes.values())}")
    
    runner = ExperimentRunner(data, n_experiments=100)

    print("Method 1: Random selection")
    random_agent = RandomAgent()
    random_results = runner.run_all(random_agent)
    runner.print_table("Random selection", random_results)
    

    print("Method 2: Greedy (score of interest)")
    greedy_agent = GreedyAgent()
    greedy_results = runner.run_all(greedy_agent)
    runner.print_table("Greedy", greedy_results)
    


    print("Method 3: Q-learning")   
    q_agent = QLearningAgent(epsilon=0.0)  # with no exploration
    model_path = 'models/q_learning.pkl'
    if os.path.exists(model_path):
        q_agent.load(model_path)
    else:
        print("No model")
        q_agent.epsilon = 1.0
        q_agent.train(data, num_episodes=5000, verbose=True)
        os.makedirs('models', exist_ok=True)
        q_agent.save(model_path)
    
    q_agent.epsilon = 0.0 
    q_results = runner.run_all(q_agent)
    runner.print_table("Q-learning", q_results)
  
    print("SUMMARY")
    
    methods = [
        ("Random", random_results),
        ("Greedy", greedy_results),
        ("Q-learning", q_results),
    ]
    
    for name, results in methods:
        means = [r.mean for r in results.values()]
        print(f"{name:<15} Overall Mean: {np.mean(means):.4f}")

if __name__ == "__main__":
    main()

import os
import numpy as np
from src.data_loader import DataLoader
from src.agents.q_learning_agent import QLearningAgent


def main():
    np.random.seed(42)
    
    # Load data
    print("Loading data...")
    data = DataLoader('data/cities.tsv', 'data/routes.tsv')
    print(f"Loaded {len(data.cities)} cities, "
          f"{sum(len(r) for r in data.routes.values())} routes")
    
    # Create agent
    agent = QLearningAgent(
        learning_rate=0.1,
        discount_factor=0.95,
        epsilon=1.0,
        epsilon_decay=0.9995,
        epsilon_min=0.01,
        num_bins=10
    )
    
    # Train
    print("\nTraining Q-Learning agent...")
    print("This may take a few minutes...\n")
    
    agent.train(
        data,
        num_episodes=10000,
        time_constraints=[10800, 18000, 36000, 90000, 360000],
        price_constraints=[50, 200, 500, 1000, 10000],
        verbose=True
    )
    
    # Save
    os.makedirs('models', exist_ok=True)
    agent.save('models/q_learning.pkl')
    
    print(f"\nTraining complete!")
    print(f"Episodes: {agent.episodes_trained}")
    print(f"Q-table entries: {len(agent.q_table)}")
    print(f"Final epsilon: {agent.epsilon:.4f}")


if __name__ == "__main__":
    main()
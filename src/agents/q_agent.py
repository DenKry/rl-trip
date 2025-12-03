
import numpy as np
import pickle
from collections import defaultdict
from .base_agent import BaseAgent
from ..environment import TripEnvironment

class QLearningAgent(BaseAgent):   
    def __init__(self,
                 learning_rate=0.1,
                 discount_factor=0.95,
                 epsilon=1.0,
                 epsilon_decay=0.9995,
                 epsilon_min=0.01,
                 num_bins=10):
        super().__init__("QLearning")
        
        self.lr = learning_rate
        self.gamma = discount_factor
        self.epsilon = epsilon
        self.epsilon_decay = epsilon_decay
        self.epsilon_min = epsilon_min
        self.num_bins = num_bins
        
        self.q_table = defaultdict(float)
        
        self.training_scores = []
        self.episodes_trained = 0
    
    def _get_q_key(self, state, action):
        state_key = state.to_tuple(self.num_bins)
        action_key = action.to_tuple(self.num_bins)
        return (state_key, action_key)
    
    def _get_q_value(self, state, action):
        return self.q_table[self._get_q_key(state, action)]
    
    def _set_q_value(self, state, action, value):
        self.q_table[self._get_q_key(state, action)] = value
    
    def select_action(self, env, state):
        actions = env.get_available_actions()
        if not actions:
            return None
        
        if np.random.random() < self.epsilon:
            return np.random.choice(actions)
        
        q_values = [self._get_q_value(state, a) for a in actions]
        max_q = max(q_values)
        
        best_actions = [a for a, q in zip(actions, q_values) if q == max_q]
        return np.random.choice(best_actions)
    
    def train_step(self, state, action, reward, next_state, next_actions, done):
        current_q = self._get_q_value(state, action)
        
        if done or not next_actions:
            target = reward
        else:
            max_next_q = max(self._get_q_value(next_state, a) for a in next_actions)
            target = reward + self.gamma * max_next_q
        
        # Q(s,a) = Q(s,a) + lr * (target - Q(s,a))
        new_q = current_q + self.lr * (target - current_q)
        self._set_q_value(state, action, new_q)
    
    def train_episode(self, env):
        state = env.reset()
        done = False
        
        while not done:
            action = self.select_action(env, state)
            if action is None:
                break
            
            next_state, reward, done = env.step(action)
            next_actions = env.get_available_actions()
            
            self.train_step(state, action, reward, next_state, next_actions, done)
            
            state = next_state
        
        self.epsilon = max(self.epsilon_min, self.epsilon * self.epsilon_decay)
        
        score = env.get_total_score()
        self.training_scores.append(score)
        self.episodes_trained += 1
        
        return score
    
    def train(self, data, num_episodes=10000,
              time_constraints=None,
              price_constraints=None,
              verbose=True):
                
        if time_constraints is None:
            time_constraints = [10800, 18000, 36000, 90000, 360000]
        if price_constraints is None:
            price_constraints = [50, 200, 500, 1000, 10000]
        
        city_names = data.get_city_names()
        
        for episode in range(num_episodes):
            max_time = np.random.choice(time_constraints)
            max_price = np.random.choice(price_constraints)
            start_city = np.random.choice(city_names)
            
            env = TripEnvironment(data, max_time, max_price, start_city)
            self.train_episode(env)
            
            if verbose and (episode + 1) % 1000 == 0:
                avg_score = np.mean(self.training_scores[-1000:])
                print(f"Episode {episode + 1}/{num_episodes} | "
                      f"Avg score: {avg_score:.4f} | "
                      f"Epsilon: {self.epsilon:.4f} | "
                      f"Q-table size: {len(self.q_table)}")
    
    def save(self, filepath):
        data = {
            'q_table': dict(self.q_table),
            'epsilon': self.epsilon,
            'episodes_trained': self.episodes_trained,
            'training_scores': self.training_scores,
            'num_bins': self.num_bins,
        }
        with open(filepath, 'wb') as f:
            pickle.dump(data, f)
    
    def load(self, filepath):
        with open(filepath, 'rb') as f:
            data = pickle.load(f)
        self.q_table = defaultdict(float, data['q_table'])
        self.epsilon = data.get('epsilon', self.epsilon_min)
        self.episodes_trained = data.get('episodes_trained', 0)
        self.training_scores = data.get('training_scores', [])
        self.num_bins = data.get('num_bins', self.num_bins)
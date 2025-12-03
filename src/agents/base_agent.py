
from abc import ABC, abstractmethod
from ..environment import TripEnvironment, Action, State


class BaseAgent(ABC):
    def __init__(self, name):
        self.name = name
    
    @abstractmethod
    def select_action(self, env, state):
        pass
    
    def run_episode(self, env):
        state = env.reset()
        done = False
        
        while not done:
            action = self.select_action(env, state)
            if action is None:
                break
            state, _, done = env.step(action)
        
        return env.get_total_score()
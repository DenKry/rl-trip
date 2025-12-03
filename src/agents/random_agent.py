
import random
from .base_agent import BaseAgent


class RandomAgent(BaseAgent):
    def __init__(self):
        super().__init__("Random")
    
    def select_action(self, env, state):
        actions = env.get_available_actions()
        if not actions:
            return None
        return random.choice(actions)
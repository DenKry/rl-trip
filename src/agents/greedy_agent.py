
from .base_agent import BaseAgent
from ..environment import TripEnvironment, Action, State


class GreedyAgent(BaseAgent):  
    def __init__(self):
        super().__init__("Greedy_HighestScore")
    
    def select_action(self, env, state):
        actions = env.get_available_actions()
        if not actions:
            return None
        
        unvisited_actions = [a for a in actions if a.score_gain > 0]
        
        if unvisited_actions:
            return max(unvisited_actions, key=lambda a: a.score_gain)
        else:
            return min(actions, key=lambda a: a.route.price)
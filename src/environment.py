
from dataclasses import dataclass
from .data_loader import DataLoader, Route


@dataclass
class State:
    time_left: float           # Normalized (0-1)
    price_left: float          # Normalized (0-1)
    total_score: float         # Accumulated score
    num_visited: int           # Cities visited count
    num_reachable_new: int     # Reachable unvisited cities count
    max_reachable_score: float # Best score among reachable unvisited
    min_time_to_new: float     # Normalized min time to reach unvisited city
    min_price_to_new: float    # Normalized min price to reach unvisited city
    
    def to_tuple(self, num_bins=10):
        def discretize(val, bins=num_bins):
            return min(int(val * bins), bins - 1)
        
        return (
            discretize(self.time_left),
            discretize(self.price_left),
            discretize(min(self.total_score / 10.0, 1.0)),
            min(self.num_visited, 15),
            min(self.num_reachable_new, 10),
            discretize(self.max_reachable_score),
        )


@dataclass
class Action:
    target_city: str
    route: Route
    score_gain: float
    time_ratio: float
    price_ratio: float
    
    def to_tuple(self, num_bins=10):
        def discretize(val, bins=num_bins):
            val = max(0.0, min(1.0, val))
            return min(int(val * bins), bins - 1)
        
        return (
            discretize(self.score_gain),
            discretize(self.time_ratio),
            discretize(self.price_ratio),
        )


class TripEnvironment:  
    def __init__(self, data, max_time, max_price, start_city):
        self.data = data
        self.max_time = max_time
        self.max_price = max_price
        self.start_city = start_city
        
        self.current_city = ""
        self.time_spent = 0
        self.money_spent = 0.0
        self.visited = set()
        self.total_score = 0.0
        self.path = []
        
        self.reset()
    
    def reset(self):
        self.current_city = self.start_city
        self.time_spent = 0
        self.money_spent = 0.0
        self.visited = {self.start_city}
        self.total_score = self.data.get_city_score(self.start_city)
        self.path = [self.start_city]
        return self._compute_state()
    
    def _compute_state(self):
        time_left = max(0, self.max_time - self.time_spent)
        price_left = max(0, self.max_price - self.money_spent)
        
        time_left_norm = time_left / self.max_time if self.max_time > 0 else 0
        price_left_norm = price_left / self.max_price if self.max_price > 0 else 0
        
        actions = self.get_available_actions()
        new_city_actions = [a for a in actions if a.score_gain > 0]
        
        if new_city_actions:
            max_score = max(a.score_gain for a in new_city_actions)
            min_time = min(a.route.time for a in new_city_actions) / self.max_time
            min_price = min(a.route.price for a in new_city_actions) / self.max_price
        else:
            max_score = 0.0
            min_time = 1.0
            min_price = 1.0
        
        return State(
            time_left=time_left_norm,
            price_left=price_left_norm,
            total_score=self.total_score,
            num_visited=len(self.visited),
            num_reachable_new=len(new_city_actions),
            max_reachable_score=max_score,
            min_time_to_new=min_time,
            min_price_to_new=min_price,
        )
    
    def get_available_actions(self):
        actions = []
        time_left = self.max_time - self.time_spent
        price_left = self.max_price - self.money_spent
        
        for route in self.data.get_routes_from(self.current_city):
            if route.time <= time_left and route.price <= price_left:
                is_new = route.to_city not in self.visited
                score_gain = self.data.get_city_score(route.to_city) if is_new else 0.0
                
                actions.append(Action(
                    target_city=route.to_city,
                    route=route,
                    score_gain=score_gain,
                    time_ratio=route.time / time_left if time_left > 0 else 1.0,
                    price_ratio=route.price / price_left if price_left > 0 else 1.0,
                ))
        
        return actions
    
    def step(self, action):

        self.current_city = action.target_city
        self.time_spent += action.route.time
        self.money_spent += action.route.price
        self.path.append(action.target_city)
        
        reward = 0.0
        if action.target_city not in self.visited:
            reward = self.data.get_city_score(action.target_city)
            self.total_score += reward
            self.visited.add(action.target_city)
        
        new_state = self._compute_state()
        done = len(self.get_available_actions()) == 0
        
        return new_state, reward, done
    
    def get_total_score(self):
        return self.total_score
    
    def get_path(self):
        return self.path.copy()
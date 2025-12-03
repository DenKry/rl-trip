
import pandas as pd
from dataclasses import dataclass


@dataclass
class City:
    name: str
    score: float
    x: float
    y: float


@dataclass
class Route:
    from_city: str
    to_city: str
    time: int      # sec
    price: float   # EUR


class DataLoader:  
    def __init__(self, cities_path, routes_path):
        self.cities = {}
        self.routes = {}
        self._load_cities(cities_path)
        self._load_routes(routes_path)
    
    def _load_cities(self, path):
        df = pd.read_csv(path, sep="\t", header=None, names=["name", "score", "x", "y"])
        for _, row in df.iterrows():
            self.cities[row["name"]] = City(
                name=row["name"],
                score=float(row["score"]),
                x=float(row["x"]),
                y=float(row["y"])
            )
    
    def _load_routes(self, path):
        df = pd.read_csv(path, sep="\t", header=None, names=["from_city", "to_city", "time", "price"])
        for _, row in df.iterrows():
            from_city = row["from_city"]
            to_city = row["to_city"]
            
            if from_city not in self.routes:
                self.routes[from_city] = {}
            
            self.routes[from_city][to_city] = Route(
                from_city=from_city,
                to_city=to_city,
                time=int(row["time"]),
                price=float(row["price"])
            )
    
    def get_city_names(self):
        return list(self.cities.keys())
    
    def get_city_score(self, city_name):
        return self.cities[city_name].score
    
    def get_routes_from(self, city):
        if city in self.routes:
            return list(self.routes[city].values())
        return []
    
    def get_route(self, from_city, to_city):
        if from_city in self.routes and to_city in self.routes[from_city]:
            return self.routes[from_city][to_city]
        return None
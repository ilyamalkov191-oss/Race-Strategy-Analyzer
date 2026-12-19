class Driver:
    def __init__(self, name, team):
        self.lap_times = []
        self.name = name
        self.team = team
    def add_lap(self, time):
        self.lap_times.append(time)
    def average_lap(self):
        if len(self.lap_times) == 0:
            return 0
        return sum(self.lap_times) / len(self.lap_times)
    def best_lap(self):
        if len(self.lap_times) == 0:
            return 0
        return min(self.lap_times)
    def lap_range(self):
        if len(self.lap_times) == 0:
            return 0
        return max(self.lap_times) - min(self.lap_times)
    def lap_count(self):
        return len(self.lap_times)
    
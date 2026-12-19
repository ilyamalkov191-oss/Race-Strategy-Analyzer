from driver import Driver
class Race:
    def __init__(self, name):
        self.name = name
        self.drivers = []
    def add_driver(self, driver):
        self.drivers.append(driver)
    def results(self):
        sorted_drivers = sorted(self.drivers, key=lambda driver: driver.average_lap())
        leader_time = sorted_drivers[0].average_lap()
        for i in sorted_drivers:
            gap = i.average_lap() - leader_time
            lap_range = i.lap_range()
            len_laps = i.lap_count()
            print(f'{i.name} | {i.team} | Average: {i.average_lap():.3f} | Best: {i.best_lap():.3f} | Gap: +{gap:.3f}s | Range: {lap_range:.3f}s | Laps: {len_laps}')
    def save_report(self, filename):
        sorted_drivers = sorted(self.drivers, key=lambda driver: driver.average_lap())
        with open(filename, 'w') as file:
            file.write(f'{self.name.upper()} - RACE REPORT\n\n')
            leader_time = sorted_drivers[0].average_lap()
            for position, driver in enumerate(sorted_drivers, start=1):
                gap = driver.average_lap() - leader_time
                file.write(
                    f'{position}. {driver.name} | {driver.team}\n'
                    f'Average: {driver.average_lap():.3f}\n'
                    f'Best: {driver.best_lap():.3f}\n'
                    f'Gap: +{gap:.3f}s\n'
                    f'Laps: {driver.lap_count()}\n\n'
            )
import csv
from driver import Driver
def load_csv(race, filename):
        with open(filename, 'r') as file:
            reader = csv.DictReader(file)

            for row in reader:
                try:
                    lap_time = float(row['lap_time'])
                except ValueError:
                    print('Invalid lap time')
                    continue
                found = False

                for driver in race.drivers:
                    if driver.name == row['driver']:
                        driver.add_lap(lap_time)
                        found = True
                        break

                if not found:
                    pilot = Driver(row['driver'], row['team'])
                    pilot.add_lap(lap_time)
                    race.add_driver(pilot)
    
from race import Race
from data_loader import load_csv
race = Race('Abu Dhabi GP')
load_csv(race, 'lap_times.csv')
race.results()
race.save_report('race_report.txt')
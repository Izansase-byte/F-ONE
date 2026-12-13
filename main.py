import csv

def data():
    stints = open("stints.csv", "r")
    laps = open("laps.csv", "r")
    laps_read = csv.DictReader(laps)
    lap_number = len(list(laps_read)) - 1
    for row in laps_read:
        print(row['date_start'], row['duration_sector_1'])
    return print(lap_number)

data()
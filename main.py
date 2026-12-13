import csv

def data(stints,laps):
    stints = open(stints, "r")
    laps = open(laps, "r")
    lap = 0
    proccessed_laps = []

    laps_read = list(csv.DictReader(laps))
    stints_read = list(csv.DictReader(stints))
    lap_number = len(laps_read)
    for row in laps_read:
        lap_time = float(row['duration_sector_1']) + float(row['duration_sector_2']) + float(row['duration_sector_3'])
        lap_time = round(lap_time, 3)
        lap = int(row['lap_number'])
        for rows in stints_read:
            tire_compound = (rows['compound'])
            lap_starts = int(rows['lap_start'])
            lap_ends = int(rows['lap_end'])
            compound_original_age = float(rows['tyre_age_at_start'])
            if lap_starts <= lap <= lap_ends:
                break
        compound_lap = lap - lap_starts + compound_original_age
        compound_original_age = 0
        if lap_starts != lap and lap_ends != lap:
            print(f"Lap: {lap} | Tire Compound: {tire_compound} | Tire age: {compound_lap} | Lap time: {lap_time}")
            proccessed_laps.append([lap, tire_compound, compound_lap, lap_time])
    stints.close()
    laps.close()
    return proccessed_laps

def MSE(real, predicted):
    return ((real - predicted) ** 2).mean()

def weight_gradient(real, predicted,tire_age):
    dw = 2/predicted.len() * (predicted - real) * tire_age)


def model(laps):
    compound_age = 0
    b = 0
    weight = 0
    y = compound_age*weight + b


data("stints.csv","laps.csv")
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
        median = 0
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
        if lap_starts != lap and lap_ends != lap :
            print(f"Lap: {lap} | Tire Compound: {tire_compound} | Tire age: {compound_lap} | Lap time: {lap_time}")
            proccessed_laps.append([lap, tire_compound, compound_lap, lap_time])
    stints.close()
    laps.close()
    return proccessed_laps

def filter_laps(lap_info,max_dif):
    proccessed_laps = []
    lap_times = []
    median = 0
    for i in range(len(lap_info)):
        lap_times.append(lap_info[i][3])
    lap_times.sort()
    if len(lap_times) % 2 != 0:
        median = lap_times[int(round(len(lap_times) / 2,1))]
    elif len(lap_times) % 2 == 0:
        median = lap_times[int(round(len(lap_times) / 2,1))] + lap_times[int(round(len(lap_times) / 2)) -1]
        median = median / 2
    for i in range(len(lap_times)):
        dif = abs(lap_info[i][3] - median)
        dif = dif / median
        dif = dif * 100
        if dif <= max_dif:
            proccessed_laps.append(lap_info[i])
    return proccessed_laps

def split_data(lap_info,train_ratio):
    if train_ratio >= 1 or train_ratio <= 0:
        print("Error: The training ratio is at 0% or 100%")
    train_data = []
    test_data = []
    split = int(len(lap_info) * train_ratio)
    for i in range(len(lap_info)):
        if i < split:
            train_data.append(lap_info[i])
        else:
            test_data.append(lap_info[i])
    return train_data, test_data
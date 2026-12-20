import csv

from preprocessing import full_data_standarization


def data(stints,laps):
    stints = open(stints, "r")
    laps = open(laps, "r")
    proccessed_laps = []
    lap_starts = 0
    lap_ends = 0
    compound_original_age = 0
    tire_compound = ""

    laps_read = list(csv.DictReader(laps))
    stints_read = list(csv.DictReader(stints))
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
        if lap_starts != lap and lap_ends != lap :
            print(f"Lap: {lap} | Tire Compound: {tire_compound} | Tire age: {compound_lap} | Lap time: {lap_time}")
            proccessed_laps.append([lap, tire_compound, compound_lap, lap_time])
    standard_processed_laps = full_data_standarization(proccessed_laps)
    stints.close()
    laps.close()
    return standard_processed_laps[0], standard_processed_laps[1]

def filter_laps(lap_info,max_dif):
    if not lap_info:
        raise ValueError("Cannot filter a empty list")
        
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
    if median <= 0:
        raise ValueError("Error: The median lap time cannot be less than 0")
    for i in range(len(lap_times)):
        dif = abs(lap_info[i][3] - median)
        dif = dif / median
        dif = dif * 100
        if dif <= max_dif:
            proccessed_laps.append(lap_info[i])
        if len(proccessed_laps) == 0:
            raise ValueError("Error: The filter emptied the list")
        if max_dif <= 0:
            raise ValueError("It needs to have different laps")
    return proccessed_laps

def split_data(lap_info,train_ratio):
    if train_ratio >= 1 or train_ratio <= 0:
        raise ValueError("Error: The training ratio is at 0% or 100%")
    elif len(lap_info) < 2:
        raise ValueError("Error: You need more laps")
    elif train_ratio < 0 or train_ratio >= 1:
        raise ValueError("Error: The training ratio has to be between 0 and 1")
    train_data = []
    test_data = []
    split = int(len(lap_info) * train_ratio)
    if split == 0:
        raise ValueError("Error: The training list is empty")
    elif split >= len(lap_info):
        raise ValueError("Error: The test list is empty")
    for i in range(len(lap_info)):
        if i < split:
            train_data.append(lap_info[i])
        else:
            test_data.append(lap_info[i])
    return train_data, test_data
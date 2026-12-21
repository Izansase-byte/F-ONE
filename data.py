import csv

import numpy as np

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
        soft = 0
        medium = 0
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
        if tire_compound == "SOFT":
            soft = 1
            medium = 0
        elif tire_compound == "MEDIUM":
            soft = 0
            medium = 1
        else:
            soft = 0
            medium = 0
        if lap_starts != lap and lap_ends != lap :
            print(f"Lap: {lap} | Tire Compound: {tire_compound} | Tire age: {compound_lap} | Lap time: {lap_time}")
            proccessed_laps.append([lap, soft, medium, compound_lap, lap_time])
    x = np.array(proccessed_laps, dtype=float)
    stints.close()
    laps.close()
    return x

def filter_laps(lap_info,max_dif):
    if len(lap_info) == 0:
        raise ValueError("Cannot filter a empty list")
        
    lap_times = lap_info[:, 4]
    median =  np.median(lap_times)
    dif = np.abs(lap_times - median) / median * 100
    mask = dif <= max_dif
    proccessed_laps = lap_info[mask]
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
    split = int(len(lap_info) * train_ratio)
    train_data = lap_info[:split]
    test_data = lap_info[split:]
    return train_data, test_data

import numpy as np


def standarization(data,mean0,standard):
    if standard == 0:
        standard = 1.0
    return np.subtract(data, mean0) / standard

def full_data_standarization(data):
    tire_age = []
    lap = []
    data2 = []
    for i in range(len(data)):
        lap.append(data[i][0])
        tire_age.append(data[i][2])

    tire_age = np.array(tire_age, dtype=float)
    lap = np.array(lap, dtype=float)

    tire_age_mean = np.mean(tire_age)
    lap_mean = np.mean(lap)

    tire_age_deviation = np.std(tire_age)
    lap_deviation = np.std(lap)

    tire_age_standard = standarization(tire_age,tire_age_mean,tire_age_deviation)
    lap_standard = standarization(lap,lap_mean,lap_deviation)

    for i in range(len(data)):
        data2.append([lap_standard[i],data[i][1],tire_age_standard[i],data[i][3]])
    info = {
        "tire_age_mean": tire_age_mean,
        "tire_age_deviation": tire_age_deviation,
        "lap_mean": lap_mean,
        "lap_deviation": lap_deviation
    }

    return data2,info

def apply_standarization(data,info):
    lap = []
    tire_age = []
    data2 = [] 
    for i in range(len(data)):
        lap.append(data[i][0])
        tire_age.append(data[i][2])
    lap = np.array(lap, dtype=float)
    tire_age = np.array(tire_age, dtype=float)
    lap_standard = standarization(lap,info["lap_mean"],info["lap_deviation"])
    tire_age_standard = standarization(tire_age,info["tire_age_mean"],info["tire_age_deviation"])

    for i in range(len(data)):
        data2.append([lap_standard[i],data[i][1],tire_age_standard[i],*data[i][3:]])
    return data2

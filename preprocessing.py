import numpy as np


def standarization(data,mean0,standard):
    if standard == 0:
        standard = 1.0
    return np.subtract(data, mean0) / standard

def full_data_standarization(data):
    
    lap = data[:, 0]
    tire_age = data[:, 3]
    

    tire_age_mean = np.mean(tire_age)
    lap_mean = np.mean(lap)

    tire_age_deviation = np.std(tire_age)
    lap_deviation = np.std(lap)

    tire_age_standard = standarization(tire_age,tire_age_mean,tire_age_deviation)
    lap_standard = standarization(lap,lap_mean,lap_deviation)

    data2 = data.copy()
    data2[:, 0] = lap_standard
    data2[:, 3] = tire_age_standard
    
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
    lap = data(data[:,0])
    tire_age = data(data[:,3])
    lap = np.array(lap, dtype=float)
    tire_age = np.array(tire_age, dtype=float)
    lap_standard = standarization(lap,info["lap_mean"],info["lap_deviation"])
    tire_age_standard = standarization(tire_age,info["tire_age_mean"],info["tire_age_deviation"])

    data2 = data.copy()
    
    data2[:, 0] = lap_standard
    data2[:, 3] = tire_age_standard
    
    return data2



def mean(data):
   x = sum(data)
   x = x / len(data)

   return x


def standard_deviation(data):
    x = mean(data)
    total = 0

    for i in range(len(data)):
        dev = data[i] - x
        dev = dev**2
        total = total + dev
    total = total / len(data)
    total = total**0.5
    return total

def standarization(data,mean0,standard):
    total = []
    for i in range(len(data)):
        z = data[i] - mean0
        z = z / standard
        total.append(z)
    return total

def full_data_standarization(data):
    tire_age = []
    lap = []
    data2 = []
    for i in range(len(data)):
        lap.append(data[i][0])
        tire_age.append(data[i][2])
        
    tire_age_mean = mean(tire_age)
    lap_mean = mean(lap)

    tire_age_deviation = standard_deviation(tire_age)
    lap_deviation = standard_deviation(lap)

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
    lap_standard = standarization(lap,info["lap_mean"],info["lap_deviation"])
    tire_age_standard = standarization(tire_age,info["tire_age_mean"],info["tire_age_deviation"])

    for i in range(len(data)):
        data2.append([lap_standard[i],data[i][1],tire_age_standard[i],*data[i][3:]])
    return data2
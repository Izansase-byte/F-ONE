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


def mse(real, predicted):
    total_error = 0
    for i in range(len(real)):
        total_error=total_error+(real[i]-predicted[i])**2
    total_error = total_error/len(real)
    return total_error

def weight_gradient(real, predicted,tire_age):
    error = []
    all = []
    total_product = 0
    for i in range(len(real)):
        error.append(predicted[i] - real[i])
        all.append(tire_age[i]*error[i])
    for i in range(len(all)):
        total_product=all[i]+total_product
    total_product = total_product / len(real)
    dw = 2 * total_product
    return dw

def bias_gradient(real, predicted):
    error = []
    total_product = 0
    for i in range(len(real)):
        error.append(predicted[i] - real[i])
    for i in range(len(error)):
        total_product=error[i]+total_product
    total_product = total_product / len(real)
    db = 2 * total_product
    return db

def model(weight,bias,lap_info):
    compound_age = []
    lap_prediction = []
    for i in range(len(lap_info)):
        compound_age.append(lap_info[i][2])
    for i in range(len(compound_age)):
        x = compound_age[i]*weight + bias
        lap_prediction.append(x)
    return lap_prediction

def train(lap_info,learning_rate,epochs):
    weight = 0.0
    bias = 0.0
    real = []
    tire_age = []
    loss_history = []
    for i in range(len(lap_info)):
        real.append(lap_info[i][3])
        tire_age.append(lap_info[i][2])
    for i in range(epochs):
        prediction = model(weight,bias,lap_info)
        loss = mse(real,prediction)
        loss_history.append(loss)
        dw = weight_gradient(real,prediction,tire_age)
        db = bias_gradient(real,prediction)
        weight = weight - learning_rate * dw
        bias = bias - learning_rate * db
        if i % 100 == 0:
            print(f"Epoch{i} | MSE: {loss} | Weight: {weight} | Bias: {bias}")

    return weight, bias, loss_history

lap_info = data("stints.csv","laps.csv")
lap_info = filter_laps(lap_info,1)
model_test = []
model_test.append(train(lap_info,0.0001,100000))

#No filter | Epoch99900 | MSE: 17.366135327285416 | Weight: 0.023909446068483633 | Bias: 98.17943903436989
#3% filter | Epoch99900 | MSE: 1.715751543825106 | Weight: 0.09208261151960741 | Bias: 96.88346500598104
#1% filter | Epoch99900 | MSE: 0.3032167559361774 | Weight: 0.050866171903077254 | Bias: 97.20876603223728
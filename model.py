from metrics import mse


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
    x = []
    compound_age = []
    lap_number = []
    soft = []
    medium = []
    lap_prediction = []
    for i in range(len(lap_info)):
        compound_age.append(lap_info[i][2])
        lap_number.append(lap_info[i][0])
        if lap_info[i][1] == "SOFT":
            soft.append(1)
            medium.append(0)
        elif lap_info[i][1] == "MEDIUM":
            soft.append(0)
            medium.append(1)
        else:
            soft.append(0)
            medium.append(0)
    for i in range(len(compound_age)):
        x = compound_age[i] * weight[0]
        x = x + lap_number[i] * weight[1]
        x = x + soft[i] * weight[2]
        x = x + medium[i] * weight[3]
        x = x + bias
        lap_prediction.append(x)
    return lap_prediction

def train(lap_info,learning_rate,epochs,x):
    weight = []
    dw = []
    bias = 0.0
    real = []
    tire_age = []
    lap_number = []
    soft = []
    medium = []
    loss_history = []
    for i in range(len(lap_info)):
        real.append(lap_info[i][3])
        tire_age.append(lap_info[i][2])
        lap_number.append(lap_info[i][0])
        if lap_info[i][1] == "SOFT":
            soft.append(1)
            medium.append(0)
        elif lap_info[i][1] == "MEDIUM":
            soft.append(0)
            medium.append(1)
        else:
            soft.append(0)
            medium.append(0)
    for i in range(4):
        dw.append(0.0)
        weight.append(0.0)
    for i in range(epochs):
        prediction = model(weight,bias,lap_info)
        loss = mse(real,prediction)
        loss_history.append(loss)
        db = bias_gradient(real,prediction)
        dw[0] = weight_gradient(real,prediction,tire_age)
        dw[1] = weight_gradient(real,prediction,lap_number)
        dw[2] = weight_gradient(real,prediction,soft)
        dw[3] = weight_gradient(real,prediction,medium)
        for j in range(len(weight)):
            weight[j] = weight[j] - learning_rate * dw[j]
        bias = bias - learning_rate * db
        if i % 100 == 0 and x == True:
            print(f"Epoch{i} | MSE: {loss} | Weights: {weight} | Bias: {bias}")
    return weight, bias, loss_history

# Weight1: Compound age
# Weight2: Lap
# Weight3: Soft compound
# Weight 4 Medium compound
# If it uses any other compound (normally hard compound) it will with the soft and medium = 0
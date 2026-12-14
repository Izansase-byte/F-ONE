from metrics import mse,mae,rmse,r_squared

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
        x = compound_age[i] * weight + bias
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
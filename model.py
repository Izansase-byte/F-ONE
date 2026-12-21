import numpy as np

from metrics import mse


def weight_gradient(real, predicted, x):
    error = predicted - real

    dw = (2 / len(real)) * (x.T @ error)
    
    return dw

def bias_gradient(real, predicted):
    error = predicted - real
    db = 2 * (np.mean(error))
    return db

def model(weight,bias,lap_info):
    lap_prediction = lap_info[:,:4] @ weight + bias
    return lap_prediction

def train(lap_info,learning_rate,epochs,somethink,min_delta):
    loss_history = []
    x = lap_info[:,:4]
    real = lap_info[:,4]
    best_loss = 1000
    patience = 0
    counter = 0
   

    weight = np.zeros(x.shape[1])

    bias = 0
    
    for i in range(epochs):
        prediction = model(weight,bias,lap_info)
        loss = mse(real,prediction)
        if loss > best_loss:
            best_loss = loss
        loss_history.append(loss)
        db = bias_gradient(real,prediction)
        dw = weight_gradient(real,prediction,x)
        weight = weight - learning_rate * dw
        bias = bias - learning_rate * db
        if i % 100 == 0 and somethink == True:
            print(f"Epoch{i} | MSE: {loss} | Weights: {weight} | Bias: {bias}")
            if loss - best_loss:
                counter = counter + 1
                if counter == min_delta:
                    break
            else:
                counter = 0
                
    return weight, bias, loss_history

# Weight1: Compound age
# Weight2: Lap
# Weight3: Soft compound
# Weight 4 Medium compound
# If it uses any other compound (normally hard compound) it will with the soft and medium = 0
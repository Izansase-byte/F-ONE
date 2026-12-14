from model import model
from metrics import mse,mae,rmse,r_squared

def baseline(train_data,test_data):
    x = 0
    predictions = []
    for i in range(len(train_data)):
        x = x + train_data[i][3]
    x = x / len(train_data)
    for i in range(len(test_data)):
        predictions.append(x)
    return predictions

def evaluate(train_data,test_data,weight,bias):
    real = []
    for i in range(len(test_data)):
        real.append(test_data[i][3])
    predictions = model(weight,bias,test_data)
    base = baseline(train_data,test_data)
    model_mse = mse(real,predictions)
    model_mae = mae(real,predictions)
    model_rmse = rmse(real,predictions)
    model_r_squared = r_squared(real,predictions)
    base_mse = mse(real,base)
    base_mae = mae(real,base)
    base_rmse = rmse(real,base)
    base_r_squared = r_squared(real,base)
    improvement = ((base_mse - model_mse) / base_mse) * 100
    metrics = [model_mse,model_mae,model_rmse,model_r_squared,base_mse,base_mae,base_rmse,base_r_squared,improvement]
    return metrics
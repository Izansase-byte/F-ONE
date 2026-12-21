from model import model
from metrics import mse,mae,rmse,r_squared

import numpy as np

def baseline(train_data,test_data):
    predictions = np.mean(train_data[:,-1])
    return predictions

def evaluate(train_data,test_data,weight,bias):

    real = test_data[:, -1]
    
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
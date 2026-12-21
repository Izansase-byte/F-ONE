import numpy as np

def mse(real, predicted):
    x = np.subtract(real,predicted)
    x = x ** 2
    x = np.mean(x)
    return x

def mae(real, predicted):
    x = np.subtract(real,predicted)
    x = np.abs(x)
    x = np.mean(x)
    return x

def rmse(real, predicted):
    error = np.sqrt(mse(real, predicted))
    return error

def r_squared(real, predicted):
    real_mean = np.mean(real)
    ss_res = np.subtract(real,predicted)
    ss_res = np.sum(ss_res ** 2)
    ss_tot =  real - real_mean
    ss_tot = np.sum(ss_tot ** 2)
    r = 1 - (ss_res / ss_tot)

    return r

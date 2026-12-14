def mse(real, predicted):
    total_error = 0
    for i in range(len(real)):
        total_error=total_error+(real[i]-predicted[i])**2
    total_error = total_error/len(real)
    return total_error

def mae(real, predicted):
    total_error = 0
    for i in range(len(real)):
        total_error=total_error+abs(real[i]-predicted[i])
    total_error = total_error/len(real)
    return total_error

def rmse(real, predicted):
    error = mse(real, predicted) ** 0.5
    return error

def r_squared(real, predicted):
    residual_error = mse(real, predicted) * len(real)
    total_error = 0
    media = 0
    for i in range(len(real)):
        media = media + real[i]
    media = media / len(real)
    for i in range(len(real)):
        total_error = total_error + ((real[i] - media) ** 2)
    r = 1 - (residual_error / total_error)
    return r
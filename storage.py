import json

import numpy as np


def save_parameters(weight,bias,learning_rate,epochs,train_laps,train_mse,version,file,file2,info):

    with open(file, 'w') as file:
        parameters = {
            "weight": weight.tolist(),
            "bias": bias,
            "learning_rate": learning_rate,
            "epochs": epochs,
            "train_laps": train_laps,
            "train_mse": train_mse,
            "version": version
        }
        json.dump(parameters, file, indent=4, allow_nan=False)

    with open(file2, 'w') as file2:
        json.dump(info, file2, indent=4, allow_nan=False)
    
def load_parameters(file):
    with open(file, 'r') as file:
        parameters = json.load(file)
        parameters["weight"] = np.array(parameters["weight"], dtype=float)

    return parameters

def load_info(file2):
    with open(file2, 'r') as file2:
        info = json.load(file2)

    return info
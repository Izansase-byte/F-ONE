import json
def save_parameters(weight,bias,learning_rate,epochs,train_laps,train_mse,version,file):

    with open(file, 'w') as file:
        parameters = {
            "weight": weight,
            "bias": bias,
            "learning_rate": learning_rate,
            "epochs": epochs,
            "train_laps": train_laps,
            "train_mse": train_mse,
            "version": version
        }
        json.dump(parameters, file, indent=4, allow_nan=False)

def load_parameters(file):
    with open(file, 'r') as file:
        parameters = json.load(file)

    return parameters
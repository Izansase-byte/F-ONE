import matplotlib.pyplot as plt

def plot_loss(loss_history):
    plt.plot(loss_history, label = "Training Loss")
    plt.plot(loss_history[0],loss_history[1])
    plt.title('F-ONE - TRAINING LOSS')
    plt.xlabel('Epoch')
    plt.ylabel('MSE')
    plt.yscale('log')
    plt.legend()
    plt.grid(True)
    plt.show()

def plot_regression(lap_info,weight,bias):
    soft_age = []
    soft_time = []
    medium_age = []
    medium_time = []
    hard_age = []
    hard_time = []
    for i in range(len(lap_info)):
        if lap_info[i][1] == "SOFT":
            soft_age.append(lap_info[i][2])
            soft_time.append(lap_info[i][3])
        if lap_info[i][1] == "MEDIUM":
            medium_age.append(lap_info[i][2])
            medium_time.append(lap_info[i][3])
        if lap_info[i][1] == "HARD":
            hard_age.append(lap_info[i][2])
            hard_time.append(lap_info[i][3])

    total_age = soft_age + medium_age + hard_age
    min_age = min(total_age)
    max_age = max(total_age)
    min_y = weight * min_age + bias
    max_y = weight * max_age + bias

    plt.plot([min_age,max_age], [min_y, max_y],color = "blue", label = "Linear Regression")
    plt.title('F-ONE - LINEAR REGRESSION')
    plt.scatter(soft_age,soft_time, color = "red", label = "Soft")
    plt.scatter(medium_age,medium_time, color = "yellow", label = "Medium")
    plt.scatter(hard_age,hard_time, color = "white", label = "Hard",edgecolor = "black")
    plt.xlabel('Tire Age (laps)')
    plt.ylabel('Lap Time (seconds)')
    plt.legend()
    plt.grid(True)
    plt.show()

def plot_predictions(real,predictions,base):
    lap_length = []
    real_lap_times = []
    for i in range(len(predictions)):
        real_lap_times.append(real[i][3])
        lap_length.append(real[i][0])
    plt.plot(lap_length,real_lap_times, label = "Real Lap Time", color = "blue")
    plt.plot(lap_length,predictions, label = "Predicted Lap Time",color = "red")
    plt.plot(lap_length,base, label = "BaseLine Lap Time", color = "green")
    plt.title('F-ONE - PREDICTIONS')
    plt.xlabel('Lap')
    plt.ylabel('Lap Time (seconds)')
    plt.legend()
    plt.grid(True)
    plt.show()

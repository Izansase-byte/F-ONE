import matplotlib.pyplot as plt

import model
from preprocessing import full_data_standarization

def ax_loss(loss_history, ax):
    ax.plot(loss_history, label="Training Loss")
    ax.set_title("F-ONE - TRAINING LOSS")
    ax.set_xlabel("Epoch")
    ax.set_ylabel("MSE")
    ax.set_yscale("log")
    ax.legend()
    ax.grid(True)


def ax_regression(lap_info, weight, bias, ax):
    soft_age = []
    soft_time = []
    medium_age = []
    medium_time = []
    hard_age = []
    hard_time = []
    info = []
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

    fixed_lap = 30

    for compound, ages, color in [
        ("SOFT", soft_age, "red"),
        ("MEDIUM", medium_age, "gold"),
        ("HARD", hard_age, "black"),
    ]:
        if not ages:
            continue

        x = [min(ages), max(ages)]

        samples = [[fixed_lap, compound, age, 0] for age in x]

        samples = full_data_standarization(samples)



        y = model.model(weight, bias, samples[0])

        ax.plot(x, y, color=color, label=f"{compound} regression")
    ax.set_title("F-ONE - MULTIPLE LINEAR REGRESSION")
    ax.scatter(soft_age, soft_time, color="red", label="Soft")
    ax.scatter(medium_age, medium_time, color="yellow", label="Medium")
    ax.scatter(hard_age, hard_time, color="white", label="Hard", edgecolor="black")
    ax.set_xlabel("Tire Age (laps)")
    ax.set_ylabel("Lap Time (seconds)")
    ax.legend()
    ax.grid(True)


def ax_predictions(real, predictions, base, ax):
    lap_length = []
    real_lap_times = []
    for i in range(len(predictions)):
        real_lap_times.append(real[i][3])
        lap_length.append(real[i][0])
    ax.plot(lap_length, real_lap_times, label="Real Lap Time", color="blue")
    ax.plot(lap_length, predictions, label="Predicted Lap Time", color="red")
    ax.plot(lap_length, base, label="BaseLine Lap Time", color="green")
    ax.set_title("F-ONE - PREDICTIONS")
    ax.set_xlabel("Lap")
    ax.set_ylabel("Lap Time (seconds)")
    ax.legend()
    ax.grid(True)


def ax_residuals(real, predictions, base, ax):
    lap_numbers = []
    model_errors = []
    base_errors = []
    for i in range(len(real)):
        lap_numbers.append(real[i][0])
        model_errors.append(predictions[i] - real[i][3])
        base_errors.append(base[i] - real[i][3])
    ax.scatter(lap_numbers, model_errors, color="red", label="Model")
    ax.scatter(lap_numbers, base_errors, color="green", label="Base")
    ax.axhline(y=0, color="black", linestyle="--")
    ax.set_title("F-ONE - ERRORS")
    ax.set_xlabel("Lap")
    ax.set_ylabel("Prediction Error (s)")
    ax.legend()
    ax.grid(True)


def dashboard(loss_history, train_data, test_data, weight, bias, predictions, base):
    fig, axes = plt.subplots(2, 2, figsize=(14, 9))
    ax_loss(loss_history, axes[0, 0])
    ax_regression(train_data, weight, bias, axes[0, 1])
    ax_predictions(test_data, predictions, base, axes[1, 0])
    ax_residuals(test_data, predictions, base, axes[1, 1])
    fig.suptitle("F-ONE - DASHBOARD")
    fig.tight_layout()
    plt.show()

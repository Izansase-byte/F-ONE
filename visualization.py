import matplotlib.pyplot as plt
import numpy as np

import model
from preprocessing import apply_standarization, full_data_standarization


def ax_loss(loss_history, ax):
    ax.plot(loss_history, label="Training Loss")
    ax.set_title("F-ONE - TRAINING LOSS")
    ax.set_xlabel("Epoch")
    ax.set_ylabel("MSE")
    ax.set_yscale("log")
    ax.legend()
    ax.grid(True)


def ax_regression(lap_info, weight, bias, info,ax):
    
    soft = lap_info[lap_info[:,1] == 1]

    medium = lap_info[lap_info[:,2] == 1]

    hard = lap_info[(lap_info[:,1] == 0) & (lap_info[:,2] == 0)]

    soft_age = soft[:,3]
    soft_time = soft[:,4]

    medium_age = medium[:,3]
    medium_time = medium[:,4]

    hard_age = hard[:,3]
    hard_time = hard[:,4]
    
    fixed_lap = 30

    for compound, ages, color in [
        ("SOFT", soft_age, "red"),
        ("MEDIUM", medium_age, "gold"),
        ("HARD", hard_age, "black"),
    ]:
        if len(ages) == 0:
            continue

        x = [min(ages), max(ages)]

        samples = np.array([[fixed_lap, int(compound == "SOFT"),int(compound == "MEDIUM"), age, 0] for age in x], dtype= float)

        samples = apply_standarization(samples,info)

        y = model.model(weight, bias, samples)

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
    real_lap_times = real[:,-1]
    lap_length = real[:,0]
    ax.plot(lap_length, real_lap_times, label="Real Lap Time", color="blue")
    ax.plot(lap_length, predictions, label="Predicted Lap Time", color="red")
    ax.axhline(
        y=base,
        label="Baseline Lap Time",
        color="green",
        linestyle="--"
    )
    ax.set_title("F-ONE - PREDICTIONS")
    ax.set_xlabel("Lap")
    ax.set_ylabel("Lap Time (seconds)")
    ax.legend()
    ax.grid(True)


def ax_residuals(real, predictions, base, ax):
    lap_numbers = real[:, 0]
    model_errors = predictions - real[:, -1]
    base_errors = base - real[:, -1]
    ax.scatter(lap_numbers, model_errors, color="red", label="Model")
    ax.scatter(lap_numbers, base_errors, color="green", label="Base")
    ax.axhline(y=0, color="black", linestyle="--")
    ax.set_title("F-ONE - ERRORS")
    ax.set_xlabel("Lap")
    ax.set_ylabel("Prediction Error (s)")
    ax.legend()
    ax.grid(True)


def dashboard(loss_history, train_data, test_data, weight, bias, predictions, base,info):
    fig, axes = plt.subplots(2, 2, figsize=(14, 9))
    ax_loss(loss_history, axes[0, 0])
    ax_regression(train_data, weight, bias,info, axes[0, 1,])
    ax_predictions(test_data, predictions, base, axes[1, 0])
    ax_residuals(test_data, predictions, base, axes[1, 1])
    fig.suptitle("F-ONE - DASHBOARD")
    fig.tight_layout()
    plt.show()

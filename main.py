import os
import time

import numpy as np

import cli
import visualization
from data import data, filter_laps, split_data
from evaluation import baseline, evaluate
from model import model, train
from preprocessing import apply_standarization, full_data_standarization
from storage import load_info, load_parameters, save_parameters


def banner():
    print(r"""
███████╗       ██████╗ ███╗   ██╗███████╗
██╔════╝      ██╔═══██╗████╗  ██║██╔════╝
█████╗  █████╗██║   ██║██╔██╗ ██║█████╗
██╔══╝  ╚════╝██║   ██║██║╚██╗██║██╔══╝
██║           ╚██████╔╝██║ ╚████║███████╗
╚═╝            ╚═════╝ ╚═╝  ╚═══╝╚══════╝

     Formula One Machine Learning
     Linear Regression Prototype
              v1.0.0
    """)


def main():
    arguments = cli.parse_arguments()
    version = "Linear Regression Prototype"
    match arguments.command:
        case "train":
            lap_info = data(arguments.stints, arguments.laps)
            lap_info = split_data(lap_info, arguments.ratio)
            
            filtered_laps = filter_laps(lap_info[0], arguments.filter)
            
            filtered_laps, info = full_data_standarization(filtered_laps)
            parameters = train(
                filtered_laps, arguments.lr, arguments.epochs, arguments.verbose, arguments.min_delta
            )
            save_parameters(
                parameters[0],
                parameters[1],
                arguments.lr,
                arguments.epochs,
                len(filtered_laps),
                parameters[2][-1],
                version,
                arguments.save,
                arguments.save_info,
                info,
            )
            print(
                f"MSE: {parameters[2][-1]} | Weight: {parameters[0]} | Bias: {parameters[1]}"
            )

        case "predict":
            parameters = load_parameters(arguments.model)
            info = load_info(arguments.info)
            weight = parameters["weight"]
            bias = parameters["bias"]
            lap_info = []
            
            lap_info = np.array([[
                arguments.lap,
                int(arguments.soft),
                int(arguments.medium),
                arguments.age,
            ]], dtype=float)
            
            lap_info = apply_standarization(lap_info, info)

            lap = model(weight, bias, lap_info)
            print(f"Lap time prediction: {lap}")

        case "evaluate":
            parameters = load_parameters(arguments.model)
            info = load_info(arguments.info)
            lap_info = data(arguments.stints, arguments.laps)
            lap_info = split_data(lap_info, arguments.ratio)
            filtered_laps = filter_laps(lap_info[0], arguments.filter)
            filtered_laps = apply_standarization(filtered_laps,info)
            test_filtered_laps = filter_laps(lap_info[1], arguments.filter)
            test_filtered_laps = apply_standarization(test_filtered_laps,info)
            metrics = evaluate(
                filtered_laps, test_filtered_laps, parameters["weight"], parameters["bias"]
            )
            print(f"""
            Model: MSE: {metrics[0]} | MAE: {metrics[1]} | RMSE: {metrics[2]} | R_squared: {metrics[3]}
            Baseline: MSE: {metrics[4]} | MAE: {metrics[5]} | RMSE: {metrics[6]} | R_squared: {metrics[7]}
            Improvement from baseline to model: {metrics[8]} """)

        case "dashboard":
            lap_info = data(arguments.stints, arguments.laps)
            info = load_info(arguments.info)
            print(info)
            lap_info = split_data(lap_info, arguments.ratio)
            filtered_laps = filter_laps(apply_standarization(lap_info[0],info), arguments.filter)
            parameters = train(
                filtered_laps, arguments.lr, arguments.epochs, arguments.verbose,arguments.min_delta
            )
            apply_standarization(lap_info[1],info)
            prediction = model(parameters[0], parameters[1], apply_standarization(lap_info[1],info))

            base = baseline(filtered_laps, lap_info[1])

            visualization.dashboard(
                parameters[2],
                filtered_laps,
                lap_info[1],
                parameters[0],
                parameters[1],
                prediction,
                base,
                info
            )


if __name__ == "__main__":
    banner()
    time.sleep(3)
    os.system("cls" if os.name == "nt" else "clear")
    main()

# No filter | Epoch99900 | MSE: 17.366135327285416 | Weight: 0.023909446068483633 | Bias: 98.17943903436989
# 3% filter | Epoch99900 | MSE: 1.715751543825106 | Weight: 0.09208261151960741 | Bias: 96.88346500598104
# 1% filter | Epoch99900 | MSE: 0.3032167559361774 | Weight: 0.050866171903077254 | Bias: 97.20876603223728

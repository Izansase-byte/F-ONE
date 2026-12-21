import argparse
import math


def parse_arguments():

    parser = argparse.ArgumentParser(
        prog="F-ONE",
        description="Formula One Machine Learning",
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True,
    )

    train_parser = subparsers.add_parser(
        "train",
        help="Train a model",
    )

    predict_parser = subparsers.add_parser(
        "predict",
        help="Predict a lap time with a model",
    )

    evaluate_parser = subparsers.add_parser(
        "evaluate",
        help="Evaluate a model",
    )

    dashboard_parser = subparsers.add_parser(
        "dashboard",
        help="Dashboard",
    )

    train_parser.add_argument(
        "--save_info",
        type = str,
        default = "info.json",
        help="Saving the info for standarizating the data from a JSON file",
    )
    train_parser.add_argument(
        "--early_stopping",
        action = "store_true",
        default = False,
        help="Tyre indication for revhe t=====prediction of lap time",
    )

    train_parser.add_argument(
        "--patience",
        default=100,
        type = int
    )

    train_parser.add_argument(
        "--min-delta",
        default=0.0000001,
        type = float
    )
    
    parser.add_argument(
        "--info",
        type = str,
        default = "info.json",
        help = "Loading the info for standarizating the data from a JSON file"
    )

    parser.add_argument(
        "--epochs",
        type=int,
        default=200000,
        help="Number of epochs for model training",
    )
    parser.add_argument(
        "--lr",
        type=float,
        default=0.0001,
        help="Learning rate for model training",
    )
    parser.add_argument(
        "--filter",
        type=float,
        default=3.0,
        help="Filter value for model training",
    )
    parser.add_argument(
        "--ratio"
        , type=float,
        default=0.8,
        help="Training/testing Ratio for model training",
    )
    predict_parser.add_argument(
        "--age",
        type=int,
        required=True,
        help="Tire age for prediction of lap time",
    )
    predict_parser.add_argument(
        "--lap",
        type=int,
        required=True,
        help="Actual lap for prediction of lap time",
    )
    predict_parser.add_argument(
        "--soft",
        action="store_true",
        default = False,
        help="Soft tire indication for prediction of lap time",
    )
    predict_parser.add_argument(
        "--medium",
        action="store_true",
        default = False,
        help="medium tire indication for prediction of lap time",
    )
    parser.add_argument(
        "--model",
        type=str,
        default="parameters.json",
        help="Loading the parameters for recreating a model from a JSON file",
    )
    parser.add_argument(
        "--laps",
        type=str,
        default="laps.csv",
        help="Laps csv file",
    )
    parser.add_argument(
        "--stints",
        type=str,
        default="stints.csv",
        help="Stints csv file",
    )
    parser.add_argument(
        "--save",
        type=str,
        default="parameters.json",
        help="Saving the model to a JSON file",
    )
    parser.add_argument(
        "--version",
        action="version",
        version="%(prog)s Linear Regression Prototype",
        help="Shows the current version",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        default=False,
        help="Show training progress",
    )

    arguments = parser.parse_args()
    
    if arguments.epochs <= 0:
        parser.error("Epochs cannot be negative or zero")
    elif arguments.lr <= 0 or not math.isfinite(arguments.lr):
        parser.error("Learning rate cannot be negative or zero")
    elif arguments.ratio <= 0 or arguments.ratio >= 1:
        parser.error("Ratio must be between 0 and 1")
    elif arguments.filter < 0 or not math.isfinite(arguments.filter):
        parser.error("Filter value cannot be less than zero")
    elif arguments.command == "predict" and arguments.age < 0:
        parser.error("Age value cannot be less than zero")
    elif arguments.command == "predict" and arguments.medium and arguments.soft:
        parser.error("You can't have more than one tire compound")

    return arguments

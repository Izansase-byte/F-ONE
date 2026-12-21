```text
███████╗       ██████╗ ███╗   ██╗███████╗
██╔════╝      ██╔═══██╗████╗  ██║██╔════╝
█████╗  █████╗██║   ██║██╔██╗ ██║█████╗
██╔══╝  ╚════╝██║   ██║██║╚██╗██║██╔══╝
██║           ╚██████╔╝██║ ╚████║███████╗
╚═╝            ╚═════╝ ╚═╝  ╚═══╝╚══════╝
```

<h3 align="center">Formula One Machine Learning</h3>

<p align="center">
  Linear Regression Prototype · v1.0.0
</p>
F-ONE is a Formula One lap time prediction tool built fully in pyhton. It uses linear regression and gradient descent that is fully implemented from scratch. It processes real world data, trains a regression model from it and evaluates its own performance.

## Features

- CSV data processing
- Automatic tire stint association
- one-hot encoding for compounds
- NumPy-based vectorized gradiendt descent 
- Median based outcast filtering
- Multipe linear regression from scratch
- Persistent standardization parameters
- Train/test dataset splitting
- Model evaluation and comparation with a baseline
- JSON savefiles for the model parameters
- CLI tool so it's "easy" to use
- Data graphics with Matplotlib

## Installation

### Requirements

- Python 3.10 or later
- NumPy
- Matplotlib

### Install dependencies

```bash
pip install numpy Matplotlib
```

## Model performance

With the new model and standardization we have a lot better model.

| Metric | Baseline | Standardized model |
|-|-|-|-|
| MSE | 1.846245 | 0.181815 |
| MAE | 1.303407 | 0.338708 |
| RMSE | 1.358766 | 0.426398 |
| R^2 | -11.527440 | -0.233683 |

@Tested at 50.000 epochs and 0.01 learning rate

## Usage

use /F-ONE 'arguments'

The cli tool has all of this arguments:

### Variable checklist

| Feature | Description |
|-|-|
| lap_number | Current race lap |
| soft | Soft compound indicator |
| medium | Medium compound indicator |
| tyre_age| Number of laps completed with these tires |

Hard is represented with both zeroes in the soft and medium space

### Command Line Arguments

| Argument | Type | Default | Description |
|---|---|---|---|
| `--epochs` | int | `200000` | Number of training iterations. |
| `--lr` | float | `0.0001` | Learning rate used by the gradient descent algorithm. |
| `--filter` | float | `3.0` | Maximum allowed percentage deviation from the median lap time. |
| `--ratio` | float | `0.8` | Proportion of the dataset used for training. |
| `--age` | int | Required | Tyre age in laps for lap time prediction. |
| `--model` | str | `parameters.json` | Path to the previously trained model. |
| `--laps` | str | `laps.csv` | Path to the CSV file containing lap data. |
| `--stints` | str | `stints.csv` | Path to the CSV file containing stint data. |
| `--save` | str | `parameters.json` | Output path for the trained model parameters. |
| `--verbose` | flag | `False` | Enable detailed training output (pending implementation). |
| `--version` | flag | — | Display the current version and exit. |
| `-h`, `--help` | flag | — | Display the help message and exit. |
| `--lap` | int | Required | Current race lap |
| `--soft` | flag | false | Select soft tires |
| `--medium` | flag | false | Select medium tires |
| `--info` | str | info.json | Load standardization parameters |
| `--save_info` | str | info.json |  |

### Available Commands

| Command | Description |
|---|---|
| `train` | Train a linear regression model and save its parameters. |
| `predict` | Predict a lap time using a previously trained model. |
| `evaluate` | Evaluate a trained model against a baseline predictor. |
| `dashboard` | Train a model and display a dashboard with four performance visualizations. |

## Model Architecture

F-ONE implements it's own multiple linear regression system, using gradient descent from scratch,
without relying on frameworks.

The model uses NumPy for vector and matrix mathematical operations, in it's uses we have predictions, gradient and parameter.

## Dataset

Thanks to openf1 for the data. https://openf1.org/

I actually use the data of the 2023 Barein GP from Alonso car (Number 14), in the future I want to use more races,cars,drivers and more data in general

### laps.csv

|Column|description|
|---|---|
|lap_number|Race lap number|
|duration_sector_1|First sector time|
|duration_sector_2|Second sector time|
|duration_sector_3|Third sector time|

### stints.csv

|Column|Description|
|---|---|
|compound|tyre compound|
|lap_start|It indicates the start of the stint|
|lap_end|It indicates the end of the stint|
|tyre_age_at_start|Initial degradation in the tyre|

## Data graphics

![Dashboard](myplot.png)

## Limitations

- Limited training dataset.
- Weather and track conditions are not considered.
- Limited generalization to unseen laps.


## Future roadmap

- [x] Linear regression
- [x] Gradient descent
- [x] Model evaluation
- [x] Data visualization
- [x] JSON persistence
- [x] Command-line interface
- [ ] Automated testing
- [x] Early stopping
- [x] Multiple linear regression
- [x] Feature normalization
- [ ] OpenF1 API integration
- [ ] Multi-driver training
- [ ] Polynomial regression
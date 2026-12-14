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
- Median based outcast filtering
- Linear regression from scratch
- Gradient descent optimization
- Train/test dataset splitting
- Model evaluation and comparation with a baseline
- JSON savefiles for the model parameters
- CLI tool so it's "easy" to use
- Data graphics with Matplotlib

## Usage

use /F-ONE 'arguments'

The cli tool has all of this arguments:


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

### Available Commands

| Command | Description |
|---|---|
| `train` | Train a linear regression model and save its parameters. |
| `predict` | Predict a lap time using a previously trained model. |
| `evaluate` | Evaluate a trained model against a baseline predictor. |
| `dashboard` | Train a model and display a dashboard with four performance visualizations. |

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

- Single-feature regression
- Limited training dataset.
- Fuel consumption is not considered.
- Tyre compounds are not distinguished by the model.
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
- [ ] Early stopping
- [ ] Multiple linear regression
- [ ] Feature normalization
- [ ] OpenF1 API integration
- [ ] Multi-driver training
- [ ] Polynomial regression
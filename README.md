# EV Charging Station Anomaly Detection

Machine learning pipeline for detecting anomalous EV charging events using unsupervised learning.

## Problem

Detect anomalous charging events from EV charging station logs using sensor readings, session information, and engineered features.

Dataset contains:

- Voltage
- Current
- Power
- Temperature
- Duration
- Energy delivered
- Error codes
- Log messages
- Session metadata

Approach:

1. Exploratory Data Analysis (EDA)
2. Feature Engineering
3. Isolation Forest anomaly detection
4. Evaluation and anomaly inspection
5. Inference pipeline

---

## Project Structure

```txt
ev-anomaly/

├── data/
│   ├── raw/
│   └── processed/

├── models/
│   └── isolation_forest.pkl

├── notebooks/
│   └── eda.ipynb

├── outputs/
│   ├── boxplots.png
│   ├── correlation_matrix.png
│   ├── distributions.png
│   ├── station_activity.png
│   └── predictions.csv

├── src/
│   ├── preprocessing.py
│   ├── feature_engineering.py
│   ├── train.py
│   ├── evaluate.py
│   └── __init__.py

├── predict.py

├── README.md
├── REPORT.md
├── AI_USAGE.md
└── requirements.txt
```

---

## Installation

Create virtual environment:

```bash
python -m venv venv
```

Activate:

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Training

Train model:

```bash
python -m src.train
```

Output:

- Trained Isolation Forest
- Saved model:
    models/isolation_forest.pkl

---

## Evaluation

Run:

```bash
python -m src.evaluate
```

Outputs:

- Anomaly samples
- Summary statistics
- Evaluation plots

---

## Inference

Predict anomalies for new logs:

```bash
python predict.py \
--input data/raw/charging_logs.csv \
--output outputs/predictions.csv
```

Output:

CSV with:

```txt
is_anomaly
```

where:

0 → normal

1 → anomaly

---

## Feature Engineering

Engineered features include:

- Energy per second
- Power-temperature ratio
- Station-normalized voltage z-score
- Time-based features:
    - Hour
    - Day
    - Weekday

---

## Model

Algorithm:

Isolation Forest

Reason:

- Unsupervised
- Handles outliers well
- Scalable
- Suitable for imbalanced anomaly detection

---

## Results

Observed anomalies include:

- Negative charging power
- Extreme temperatures
- Voltage spikes
- Physically inconsistent readings

Approximate anomaly rate:

1%

---

## Future Improvements

- Autoencoders
- Rolling statistics
- Session aggregation
- Text embedding for charger messages
- Online anomaly detection
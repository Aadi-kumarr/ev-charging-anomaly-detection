# EV Charging Station Anomaly Detection Report

## 1. Problem Understanding

The objective of this project is to identify anomalous EV charging events using historical charger logs.

Each record represents an event during a charging session and contains:

- Electrical measurements:
    - Voltage
    - Current
    - Power

- Thermal information:
    - Temperature

- Session information:
    - Duration
    - Energy delivered

- Operational metadata:
    - Error codes
    - Charger messages
    - Station identifiers
    - Timestamps

The challenge is an unsupervised anomaly detection problem because explicit labels indicating anomalous events are unavailable.

Therefore, the goal is to identify observations that significantly deviate from expected charging behavior.

---

# 2. Exploratory Data Analysis (EDA)

Dataset overview:

- Rows: 199,566
- Columns: 11
- Unique stations: 20
- Unique sessions: 4000
- Missing values: None

Initial observations:

### Sensor distributions

Observed outliers:

- Voltage:
    - Minimum ≈ 90V
    - Maximum ≈ 389V

- Temperature:
    - Minimum ≈ -4°C
    - Maximum ≈ 94°C

- Power:
    - Negative charging power observed
    - Minimum ≈ -9 kW

Negative charging power and extreme temperatures may indicate sensor failures, abnormal operating conditions, or charger faults.

---

### Correlation analysis

Strong relationships:

- duration_sec ↔ energy_kwh:
    - Correlation ≈ 0.86

Moderate relationships:

- current ↔ power_kw:
    - Correlation ≈ 0.41

Potential anomalies may violate expected relationships:

Examples:

- Long duration with low energy
- High current with abnormal power
- Extreme temperature with normal power

---

### Error code distribution

Error code:

```txt
0
```

dominated the dataset, while non-zero error codes were rare.

This suggests:

- Most charger behavior is normal
- Dataset is highly imbalanced
- Unsupervised anomaly detection is appropriate

---

# 3. Feature Engineering

Several engineered features were created to improve anomaly detection capability.

## Time features

Extracted:

- Hour
- Day
- Weekday

Purpose:

Capture temporal charging patterns.

---

## Energy rate

Feature:

```txt
energy_per_sec
```

Definition:

Energy delivered divided by event duration.

Purpose:

Detect inefficient or abnormal charging behavior.

---

## Power-temperature ratio

Feature:

```txt
power_temp_ratio
```

Purpose:

Identify unusual thermal behavior relative to power delivery.

---

## Station-normalized voltage

Feature:

```txt
voltage_station_zscore
```

Purpose:

Detect voltage anomalies relative to each station's baseline.

---

# 4. Modeling Approach

Algorithm selected:

## Isolation Forest

Reasons:

1. Unsupervised learning
2. Effective for anomaly detection
3. Handles high-dimensional data
4. Scalable to large datasets
5. Suitable for highly imbalanced problems

Configuration:

- Number of trees:
    - 100

- Contamination:

```txt
1%
```

The contamination parameter was selected based on observed rarity of anomalous behavior.

---

# 5. Evaluation Methodology

Since explicit labels were unavailable, evaluation relied on:

1. Manual inspection of detected anomalies
2. Comparison against observed outliers
3. Error code inspection
4. Physical consistency checks

Examples of detected anomalies:

Observed:

- Negative charging power
- Zero current with positive power
- Extreme temperatures
- Voltage spikes

These patterns are physically suspicious and suggest meaningful anomaly detection.

---

# 6. Results

Predicted anomalies:

```txt
1996
```

Normal observations:

```txt
197570
```

Estimated anomaly rate:

```txt
1.00%
```

Detected anomalies frequently exhibited:

- Extreme voltage values
- Negative power
- Unusual temperatures
- Physically inconsistent readings

This indicates the model captured operational deviations rather than random noise.

---

# 7. Production Considerations

Potential challenges in real deployment:

1. Concept drift
    - Charger behavior may evolve

2. Alert fatigue
    - Excessive false positives reduce usefulness

3. Station heterogeneity
    - Different stations may require separate baselines

4. Real-time processing
    - Online inference pipelines may be necessary

---

# 8. What I Would Improve With More Time

If additional time were available, several improvements could strengthen both performance and production readiness.

## 1. More advanced anomaly detection models

I would compare Isolation Forest against:

- Autoencoders
- One-Class SVM
- Deep SVDD
- Ensemble anomaly detection approaches

Different methods may capture different anomaly patterns.

---

## 2. Session-level feature engineering

Current features primarily operate at event level.

Additional session-level features could include:

- Total session energy
- Session duration statistics
- Number of events per session
- Session power variability
- Charging efficiency metrics

These may better capture anomalous charging behavior.

---

## 3. Rolling and temporal features

Future features:

- Rolling averages
- Rolling standard deviations
- Recent station behavior trends
- Temporal drift indicators

Such features could improve detection of gradual failures.

---

## 4. Message log embeddings

The `message` column currently remains underutilized.

Potential improvements:

- TF-IDF representations
- Sentence embeddings
- LLM-based semantic representations

Text patterns may provide strong fault signals.

---

## 5. Improved evaluation strategy

Without labeled anomalies, evaluation relied on manual inspection and physical consistency checks.

Future work could include:

- Synthetic anomaly injection
- Expert labeling
- Benchmark datasets
- Precision/recall analysis

---

## 6. Real-time deployment considerations

For production NOC systems, I would explore:

- Streaming inference pipelines
- Drift monitoring
- Dynamic thresholding
- Alert prioritization
- Retraining mechanisms

---

## 7. Explainability

Operational teams benefit from interpretable alerts.

Future improvements:

- Feature importance analysis
- SHAP explanations
- Root-cause summaries for anomalies

This would improve trust and usability.

---

# 9. Conclusion

This project implemented an end-to-end anomaly detection pipeline including:

- EDA
- Feature engineering
- Isolation Forest modeling
- Evaluation
- Reusable inference pipeline

The resulting system successfully identified physically suspicious charging behavior and provides a practical baseline for monitoring EV charging infrastructure.
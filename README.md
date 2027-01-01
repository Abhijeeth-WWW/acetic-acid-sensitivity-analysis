# Acetic Acid Removal: Sensitivity Analysis and Random Forest Modelling

## Project Overview

This project analyses the operating parameters of the final acetic acid removal step in an 4-isobutylacetophenone (4-iBAP) purification process. The dataset was generated from Aspen HYSYS simulation case studies for a wide range that is technically feasible. It was then cleaned to remove erroneous results such as negative power.

The objective is to investigate how different operating conditions (independent variables) influence the total power consumption(dependent variable) of the purification process and to identify which parameters are most important in predicting energy requirements.

This code, can be reused for other distillation columns.

## Dataset

The dataset contains simulation results covering five input variables and five power-related outputs.

**Input variables**
- Feed temperature
- Feed pressure
- Column condenser pressure
- Column reboiler pressure
- Reflux ratio

**Output variables**
- Heater power
- Pump power
- Condenser power
- Reboiler power
- Total power consumption

Invalid simulation results with negative total power consumption were excluded from the cleaned dataset.

## Methodology

### 1. Pearson Correlation Analysis

Pearson correlation was used to examine the linear relationships between the five operating parameters and the five power-related outputs.

A correlation heatmap was generated to visualise the strength and direction of these relationships.

### 2. Random Forest Regression

A Random Forest Regressor was developed to predict total power consumption using the five operating parameters as input features.

The dataset was divided into training and testing sets, with 80% used for training and 20% for testing.

Model performance was evaluated using:
- Mean Absolute Error (MAE)
- R-squared (R²)

Feature importance was examined using:
- Permutation importance
- Built-in Random Forest feature importance

## Results

The Random Forest model achieved an R² of approximately 0.99999 and a Mean Absolute Error of approximately 2.57 on the test dataset.

Reflux ratio was identified as the dominant predictive feature, followed by feed temperature and condenser pressure. Reboiler pressure had a smaller contribution, while feed pressure had very little predictive importance.

These results describe predictive relationships within the simulated operating conditions and should not be interpreted as proof of causal or physical effects.

## Tools and Libraries

- Python
- pandas
- matplotlib
- scikit-learn
- seaborn

## Project Structure

```text
acetic-acid-sensitivity-analysis/
│
├── data/
│   └── AA_sens_data_cleaned.csv
│
├── AA_sensitivity_analysis.py
├── AA_random_forest.py
└── README.md
```

## Limitations

The analysis is based on simulated process data rather than measurements from an operating industrial plant. Model performance was evaluated using a random train-test split, so the results demonstrate predictive performance within the sampled operating range. They do not establish performance outside that range.
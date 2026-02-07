# Google Sustainability Analytics - Smart Building Energy Consumption Analysis

## Project Overview
This project analyzes large-scale energy consumption data from smart buildings using PCA (Principal Component Analysis) for dimensionality reduction and K-Means clustering to segment buildings based on usage patterns.

## Objectives
- Identify key factors influencing energy usage patterns
- Segment buildings by consumption characteristics (peak demand, load variability, temporal patterns)
- Recommend targeted efficiency optimization strategies for each building segment

## Project Structure
```
ai_proj/
├── data/
│   ├── raw/                    # Original synthetic energy data
│   ├── processed/              # Cleaned and transformed data
│   └── results/                # Clustering and analysis results
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_preprocessing.ipynb
│   ├── 03_pca_analysis.ipynb
│   └── 04_clustering_analysis.ipynb
├── src/
│   ├── data_generator.py       # Synthetic data generation
│   ├── preprocessing.py        # Data cleaning and feature engineering
│   ├── dimensionality.py       # PCA implementation
│   ├── clustering.py           # K-Means clustering
│   └── visualization.py        # Plotting utilities
├── reports/                    # Analysis outputs and recommendations
└── models/                     # Saved models and transformers
```

## Rubric Alignment (40 marks)
- **Problem Understanding & Objective Clarity** (5 marks): Clear problem definition and analysis goals
- **Data Collection & Pre-processing** (10 marks): Comprehensive synthetic dataset with 20+ features, robust preprocessing pipeline
- **Model Development & Implementation** (12 marks): PCA for dimensionality reduction, K-Means clustering with optimal k selection
- **Performance Evaluation** (8 marks): Multiple metrics (Silhouette, Davies-Bouldin, Elbow method)
- **Innovation/Creativity** (5 marks): Advanced feature engineering, interactive visualizations, actionable recommendations

## Setup Instructions
1. Install dependencies: `pip install -r requirements.txt`
2. Generate synthetic dataset: `python src/data_generator.py`
3. Run notebooks in sequence for complete analysis

## Dataset Features (20+ dimensions)
- Peak demand (kW)
- Average daily consumption (kWh)
- Load variability metrics
- Time-based patterns (hourly, day/night, weekday/weekend)
- HVAC, lighting, equipment loads
- Building characteristics (size, age, occupancy)
- Temperature sensitivity
- Renewable energy usage

## Authors
Group Project - 4-5 Students

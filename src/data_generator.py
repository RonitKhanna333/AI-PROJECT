"""
Smart Building Energy Consumption - Synthetic Data Generator
Generates realistic energy consumption data for 1000 buildings with 20+ features
"""

import numpy as np
import pandas as pd
from datetime import datetime
import os

# Set random seed for reproducibility
np.random.seed(42)

def generate_building_profiles(n_buildings=1000):
    """
    Generate synthetic energy consumption data for smart buildings
    
    Features include:
    - Peak demand metrics
    - Load variability patterns
    - Time-based consumption (hourly, daily, seasonal)
    - Building characteristics
    - Equipment-specific loads
    """
    
    print(f"Generating synthetic data for {n_buildings} smart buildings...")
    
    # Define 4 building archetypes for realistic clustering
    archetypes = {
        'office': 0.30,      # 30% - Standard office buildings
        'retail': 0.25,      # 25% - Retail/commercial
        'residential': 0.25, # 25% - Multi-unit residential
        'industrial': 0.20   # 20% - Light industrial/warehouse
    }
    
    data = []
    
    for i in range(n_buildings):
        # Assign building type based on distribution
        rand = np.random.random()
        if rand < 0.30:
            building_type = 'office'
        elif rand < 0.55:
            building_type = 'retail'
        elif rand < 0.80:
            building_type = 'residential'
        else:
            building_type = 'industrial'
        
        # Generate features based on building type
        building_data = generate_building_features(i, building_type)
        data.append(building_data)
    
    # Create DataFrame
    df = pd.DataFrame(data)
    
    print(f"✓ Generated dataset with shape: {df.shape}")
    print(f"✓ Features: {df.shape[1]}")
    print(f"✓ Buildings: {df.shape[0]}")
    
    return df


def generate_building_features(building_id, building_type):
    """Generate realistic features for a single building based on its type"""
    
    # Base parameters by building type
    type_params = {
        'office': {
            'base_consumption': 150,
            'peak_multiplier': 1.8,
            'variability': 0.25,
            'day_night_ratio': 3.5,
            'weekday_weekend_ratio': 4.0,
            'hvac_ratio': 0.45,
            'lighting_ratio': 0.30,
            'equipment_ratio': 0.25
        },
        'retail': {
            'base_consumption': 180,
            'peak_multiplier': 2.2,
            'variability': 0.35,
            'day_night_ratio': 5.0,
            'weekday_weekend_ratio': 1.2,
            'hvac_ratio': 0.40,
            'lighting_ratio': 0.35,
            'equipment_ratio': 0.25
        },
        'residential': {
            'base_consumption': 80,
            'peak_multiplier': 1.5,
            'variability': 0.20,
            'day_night_ratio': 1.3,
            'weekday_weekend_ratio': 0.9,
            'hvac_ratio': 0.50,
            'lighting_ratio': 0.25,
            'equipment_ratio': 0.25
        },
        'industrial': {
            'base_consumption': 300,
            'peak_multiplier': 1.4,
            'variability': 0.15,
            'day_night_ratio': 1.1,
            'weekday_weekend_ratio': 5.5,
            'hvac_ratio': 0.20,
            'lighting_ratio': 0.15,
            'equipment_ratio': 0.65
        }
    }
    
    params = type_params[building_type]
    
    # Add noise to make each building unique
    noise = np.random.normal(1.0, 0.15)
    
    # Core consumption metrics
    avg_daily_consumption = params['base_consumption'] * noise
    peak_demand_kw = avg_daily_consumption * params['peak_multiplier'] * np.random.uniform(0.85, 1.15)
    
    # Load variability (coefficient of variation)
    load_variability = params['variability'] * np.random.uniform(0.7, 1.3)
    load_std_dev = avg_daily_consumption * load_variability
    
    # Time-based patterns
    day_consumption = avg_daily_consumption * params['day_night_ratio'] / (params['day_night_ratio'] + 1) * 2
    night_consumption = avg_daily_consumption * 2 - day_consumption
    
    weekday_consumption = avg_daily_consumption * params['weekday_weekend_ratio'] / (params['weekday_weekend_ratio'] + 1) * 2
    weekend_consumption = avg_daily_consumption * 2 - weekday_consumption
    
    # Hourly patterns (simplified - peak hours)
    morning_peak_kwh = peak_demand_kw * np.random.uniform(0.6, 0.8)
    afternoon_peak_kwh = peak_demand_kw * np.random.uniform(0.8, 1.0)
    evening_peak_kwh = peak_demand_kw * np.random.uniform(0.5, 0.9)
    
    # Equipment-specific loads
    hvac_load_kwh = avg_daily_consumption * params['hvac_ratio'] * np.random.uniform(0.9, 1.1)
    lighting_load_kwh = avg_daily_consumption * params['lighting_ratio'] * np.random.uniform(0.9, 1.1)
    equipment_load_kwh = avg_daily_consumption * params['equipment_ratio'] * np.random.uniform(0.9, 1.1)
    
    # Building characteristics
    building_size_sqft = avg_daily_consumption * np.random.uniform(400, 600)
    building_age_years = np.random.randint(1, 50)
    occupancy_rate = np.random.uniform(0.6, 0.95)
    
    # Energy efficiency metrics
    energy_intensity = avg_daily_consumption / (building_size_sqft / 1000)  # kWh per 1000 sqft
    power_factor = np.random.uniform(0.85, 0.98)
    
    # Temperature sensitivity
    cooling_degree_days = np.random.uniform(800, 2500)
    heating_degree_days = np.random.uniform(500, 3000)
    temp_sensitivity_kwh_per_degree = avg_daily_consumption / 30 * np.random.uniform(0.02, 0.08)
    
    # Renewable energy
    solar_generation_kwh = avg_daily_consumption * np.random.uniform(0, 0.3) if np.random.random() > 0.6 else 0
    net_consumption = max(0, avg_daily_consumption - solar_generation_kwh)
    
    # Peak demand charges (potential cost factor)
    peak_demand_charge_ratio = peak_demand_kw / avg_daily_consumption
    
    # Seasonal variation
    summer_consumption = avg_daily_consumption * np.random.uniform(1.1, 1.4)
    winter_consumption = avg_daily_consumption * np.random.uniform(0.9, 1.3)
    
    # Operating hours pattern
    operating_hours_per_day = {
        'office': np.random.uniform(10, 14),
        'retail': np.random.uniform(12, 16),
        'residential': 24,
        'industrial': np.random.uniform(16, 24)
    }[building_type]
    
    return {
        'building_id': f'BLD_{building_id:04d}',
        'building_type': building_type,
        
        # Primary consumption metrics (5)
        'avg_daily_consumption_kwh': round(avg_daily_consumption, 2),
        'peak_demand_kw': round(peak_demand_kw, 2),
        'load_variability_cv': round(load_variability, 3),
        'load_std_dev_kwh': round(load_std_dev, 2),
        'energy_intensity_kwh_per_1000sqft': round(energy_intensity, 2),
        
        # Time-based patterns (7)
        'day_consumption_kwh': round(day_consumption, 2),
        'night_consumption_kwh': round(night_consumption, 2),
        'weekday_consumption_kwh': round(weekday_consumption, 2),
        'weekend_consumption_kwh': round(weekend_consumption, 2),
        'morning_peak_kwh': round(morning_peak_kwh, 2),
        'afternoon_peak_kwh': round(afternoon_peak_kwh, 2),
        'evening_peak_kwh': round(evening_peak_kwh, 2),
        
        # Equipment loads (3)
        'hvac_load_kwh': round(hvac_load_kwh, 2),
        'lighting_load_kwh': round(lighting_load_kwh, 2),
        'equipment_load_kwh': round(equipment_load_kwh, 2),
        
        # Building characteristics (4)
        'building_size_sqft': round(building_size_sqft, 0),
        'building_age_years': building_age_years,
        'occupancy_rate': round(occupancy_rate, 3),
        'operating_hours_per_day': round(operating_hours_per_day, 1),
        
        # Temperature sensitivity (3)
        'cooling_degree_days': round(cooling_degree_days, 1),
        'heating_degree_days': round(heating_degree_days, 1),
        'temp_sensitivity_kwh_per_degree': round(temp_sensitivity_kwh_per_degree, 3),
        
        # Efficiency metrics (2)
        'power_factor': round(power_factor, 3),
        'peak_demand_charge_ratio': round(peak_demand_charge_ratio, 3),
        
        # Renewable energy (2)
        'solar_generation_kwh': round(solar_generation_kwh, 2),
        'net_consumption_kwh': round(net_consumption, 2),
        
        # Seasonal patterns (2)
        'summer_consumption_kwh': round(summer_consumption, 2),
        'winter_consumption_kwh': round(winter_consumption, 2),
    }


def add_realistic_noise_and_outliers(df, outlier_ratio=0.05):
    """Add realistic noise and some outliers to make data more realistic"""
    
    df_noisy = df.copy()
    
    # Add small random noise to all numeric columns (except IDs and categorical)
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    
    for col in numeric_cols:
        noise = np.random.normal(0, df[col].std() * 0.02, size=len(df))
        df_noisy[col] = df[col] + noise
    
    # Add some outliers (unusual buildings)
    n_outliers = int(len(df) * outlier_ratio)
    outlier_indices = np.random.choice(df.index, n_outliers, replace=False)
    
    for idx in outlier_indices:
        # Random extreme values for some features
        outlier_type = np.random.choice(['high_consumer', 'efficient', 'variable'])
        
        if outlier_type == 'high_consumer':
            df_noisy.loc[idx, 'avg_daily_consumption_kwh'] *= np.random.uniform(1.5, 2.0)
            df_noisy.loc[idx, 'peak_demand_kw'] *= np.random.uniform(1.5, 2.0)
        elif outlier_type == 'efficient':
            df_noisy.loc[idx, 'avg_daily_consumption_kwh'] *= np.random.uniform(0.5, 0.7)
            df_noisy.loc[idx, 'energy_intensity_kwh_per_1000sqft'] *= np.random.uniform(0.4, 0.6)
        else:  # variable
            df_noisy.loc[idx, 'load_variability_cv'] *= np.random.uniform(2.0, 3.0)
    
    # Ensure no negative values
    for col in numeric_cols:
        df_noisy[col] = df_noisy[col].clip(lower=0)
    
    return df_noisy


def save_dataset(df, output_dir='r:/ai_proj/data/raw'):
    """Save the generated dataset"""
    
    os.makedirs(output_dir, exist_ok=True)
    
    # Save as CSV
    csv_path = os.path.join(output_dir, 'smart_building_energy_data.csv')
    df.to_csv(csv_path, index=False)
    print(f"✓ Saved dataset to: {csv_path}")
    
    # Save metadata
    metadata = {
        'generated_on': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'n_buildings': len(df),
        'n_features': df.shape[1],
        'feature_names': list(df.columns),
        'building_types': df['building_type'].value_counts().to_dict()
    }
    
    import json
    metadata_path = os.path.join(output_dir, 'dataset_metadata.json')
    with open(metadata_path, 'w') as f:
        json.dump(metadata, f, indent=2)
    print(f"✓ Saved metadata to: {metadata_path}")
    
    # Print summary statistics
    print("\n" + "="*60)
    print("DATASET SUMMARY")
    print("="*60)
    print(f"Total Buildings: {len(df)}")
    print(f"Total Features: {df.shape[1]}")
    print(f"\nBuilding Type Distribution:")
    print(df['building_type'].value_counts())
    print(f"\nKey Statistics:")
    print(f"  Avg Daily Consumption: {df['avg_daily_consumption_kwh'].mean():.2f} ± {df['avg_daily_consumption_kwh'].std():.2f} kWh")
    print(f"  Peak Demand: {df['peak_demand_kw'].mean():.2f} ± {df['peak_demand_kw'].std():.2f} kW")
    print(f"  Load Variability: {df['load_variability_cv'].mean():.3f} ± {df['load_variability_cv'].std():.3f}")
    print("="*60)
    
    return csv_path


if __name__ == "__main__":
    print("="*60)
    print("SMART BUILDING ENERGY CONSUMPTION DATA GENERATOR")
    print("="*60)
    print()
    
    # Generate base dataset
    df = generate_building_profiles(n_buildings=1000)
    
    # Add realistic noise and outliers
    df = add_realistic_noise_and_outliers(df, outlier_ratio=0.05)
    
    # Save dataset
    csv_path = save_dataset(df)
    
    print("\n✓ Dataset generation complete!")
    print(f"✓ Ready for preprocessing and analysis")
    print(f"\nNext steps:")
    print("  1. Run notebooks/01_data_exploration.ipynb")
    print("  2. Proceed with preprocessing and PCA analysis")

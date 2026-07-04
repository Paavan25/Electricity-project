"""
ML Model Training Script
Trains a Random Forest Regressor for EV charging prediction
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestRegressor
from sklearn.multioutput import MultiOutputRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib
import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DATASET_PATH = os.path.join(BASE_DIR, 'dataset', 'ev_charging_data.csv')
MODELS_DIR = os.path.join(BASE_DIR, 'models')


def train_model():
    print("=" * 50)
    print("  ML Model Training")
    print("=" * 50)

    # Step 1: Load dataset
    print("\n1. Loading dataset...")
    df = pd.read_csv(DATASET_PATH)
    print(f"   Loaded {len(df)} records")

    # Step 2: Clean data
    print("\n2. Cleaning data...")
    df = df.dropna()
    print(f"   Records after cleaning: {len(df)}")

    # Step 3: Encode vehicle type
    print("\n3. Encoding features...")
    le = LabelEncoder()
    df['vehicle_type_encoded'] = le.fit_transform(df['vehicle_type'])

    feature_cols = [
        'vehicle_type_encoded',
        'battery_capacity_kwh',
        'current_battery_pct',
        'target_battery_pct',
        'charger_power_kw',
        'electricity_price',
    ]

    target_cols = [
        'charging_cost',
        'charging_duration_hours',
        'energy_required_kwh',
    ]

    X = df[feature_cols].values
    y = df[target_cols].values

    # Scale features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # Step 4: Split data
    print("\n4. Splitting data (80% train, 20% test)...")
    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y, test_size=0.2, random_state=42
    )
    print(f"   Training samples: {len(X_train)}")
    print(f"   Testing samples: {len(X_test)}")

    # Step 5: Train model
    print("\n5. Training Random Forest Regressor...")
    model = MultiOutputRegressor(
        RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
    )
    model.fit(X_train, y_train)
    print("   Model trained successfully!")

    # Step 6: Evaluate model
    print("\n6. Evaluating model...")
    y_pred = model.predict(X_test)

    metrics = {}
    for i, target in enumerate(target_cols):
        mae = mean_absolute_error(y_test[:, i], y_pred[:, i])
        rmse = np.sqrt(mean_squared_error(y_test[:, i], y_pred[:, i]))
        r2 = r2_score(y_test[:, i], y_pred[:, i])

        metrics[target] = {
            'mae': round(float(mae), 4),
            'rmse': round(float(rmse), 4),
            'r2': round(float(r2), 4),
        }

        print(f"\n   {target}:")
        print(f"     MAE  : {mae:.4f}")
        print(f"     RMSE : {rmse:.4f}")
        print(f"     R²   : {r2:.4f} ({r2*100:.1f}%)")

    # Overall metrics
    overall_mae = np.mean([m['mae'] for m in metrics.values()])
    overall_rmse = np.mean([m['rmse'] for m in metrics.values()])
    overall_r2 = np.mean([m['r2'] for m in metrics.values()])

    print(f"\n   Overall:")
    print(f"     MAE  : {overall_mae:.4f}")
    print(f"     RMSE : {overall_rmse:.4f}")
    print(f"     R²   : {overall_r2:.4f} ({overall_r2*100:.1f}%)")

    # Save model and artifacts
    os.makedirs(MODELS_DIR, exist_ok=True)

    joblib.dump(model, os.path.join(MODELS_DIR, 'model.pkl'))
    joblib.dump(scaler, os.path.join(MODELS_DIR, 'scaler.pkl'))
    joblib.dump(le, os.path.join(MODELS_DIR, 'label_encoder.pkl'))

    model_info = {
        'model_name': 'Random Forest Regressor',
        'feature_columns': feature_cols,
        'target_columns': target_cols,
        'vehicle_types': list(le.classes_),
        'metrics': metrics,
        'overall': {
            'mae': round(float(overall_mae), 4),
            'rmse': round(float(overall_rmse), 4),
            'r2': round(float(overall_r2), 4),
        },
    }

    with open(os.path.join(MODELS_DIR, 'model_info.json'), 'w') as f:
        json.dump(model_info, f, indent=2)

    print(f"\n7. Model saved to: {MODELS_DIR}")
    print(f"   - model.pkl")
    print(f"   - scaler.pkl")
    print(f"   - label_encoder.pkl")
    print(f"   - model_info.json")
    print("\n" + "=" * 50)
    print("  Training complete!")
    print("=" * 50)


if __name__ == '__main__':
    train_model()

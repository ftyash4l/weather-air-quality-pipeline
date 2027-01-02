import pandas as pd
import numpy as np
from prophet import Prophet
from sklearn.metrics import mean_absolute_error, mean_squared_error

# 1. Load your downloaded 2024-2026 historical data
df = pd.read_csv("historical_2024_2026.csv")
df["time"] = pd.to_datetime(df["time"])

cities = df["city"].unique()
results = []

for city in cities:
    # 2. Prepare data for this city in Prophet format (ds = date, y = target)
    city_df = df[df["city"] == city][["time", "temperature_2m_mean"]].copy()
    city_df.columns = ["ds", "y"]
    city_df = city_df.dropna()  # Remove any missing rows just in case

    # 3. Split data: TRAIN on 2024-2025, TEST on 2026
    train_df = city_df[city_df["ds"] < "2026-01-01"]
    test_df = city_df[city_df["ds"] >= "2026-01-01"].copy()

    # 4. Train Prophet ONLY on 2024-2025
    model = Prophet(yearly_seasonality=True, daily_seasonality=False)
    model.fit(train_df)

    # 5. Predict the 365 days of 2026
    future = model.make_future_dataframe(periods=len(test_df))
    forecast = model.predict(future)

    # 6. Grab only the 2026 predictions
    pred_2026 = forecast[forecast["ds"] >= "2026-01-01"][["ds", "yhat"]]

    # 7. Merge real 2026 values (y) with predicted 2026 values (yhat) by date
    comparison = pd.merge(test_df, pred_2026, on="ds", how="inner")

    # 8. Calculate MAE and RMSE
    mae = mean_absolute_error(comparison["y"], comparison["yhat"])
    rmse = np.sqrt(mean_squared_error(comparison["y"], comparison["yhat"]))

    results.append({
        "City": city,
        "MAE (°C)": round(mae, 2),
        "RMSE (°C)": round(rmse, 2)
    })

    # Optional: Save the 2026 actual vs predicted comparison for one city to plot later
    if city == "Navi Mumbai":
        comparison.columns = ["date", "actual_temp", "predicted_temp"]
        comparison.to_csv("validation_2026_navi_mumbai.csv", index=False)

# 9. Print a clean summary table for your teacher/README
results_df = pd.DataFrame(results)
print("\n=== 2026 Model Validation Results (Trained on 2024-2025) ===")
print(results_df.to_string(index=False))

# Save metrics to CSV
results_df.to_csv("model_validation_metrics.csv", index=False)
print("\nSaved metrics to 'model_validation_metrics.csv'")
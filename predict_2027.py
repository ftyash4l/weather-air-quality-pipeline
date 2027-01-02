import pandas as pd
from prophet import Prophet

df = pd.read_csv("historical_2024_2026.csv")
df["time"] = pd.to_datetime(df["time"])

all_forecasts = []

for city in df["city"].unique():
    city_df = df[df["city"] == city][["time", "temperature_2m_mean"]].copy()
    city_df.columns = ["ds", "y"]
    city_df = city_df.dropna()

    # Train on ALL 3 years (2024-2026)
    model = Prophet(yearly_seasonality=True, daily_seasonality=False)
    model.fit(city_df)

    # Predict 365 days into 2027
    future = model.make_future_dataframe(periods=365)
    forecast = model.predict(future)

    pred_2027 = forecast[forecast["ds"] >= "2027-01-01"][["ds", "yhat", "yhat_lower", "yhat_upper"]].copy()
    pred_2027["city"] = city
    pred_2027.columns = ["date", "predicted_temp", "lower_bound", "upper_bound", "city"]

    all_forecasts.append(pred_2027)

final_2027 = pd.concat(all_forecasts, ignore_index=True)
final_2027 = final_2027[["city", "date", "predicted_temp", "lower_bound", "upper_bound"]]
final_2027.to_csv("forecast_2027_all_cities.csv", index=False)
print("Saved 2027 predictions for all 5 cities to 'forecast_2027_all_cities.csv'")
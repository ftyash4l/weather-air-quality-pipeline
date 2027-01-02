import pandas as pd
import mysql.connector

# 1. Read the generated 2027 forecast CSV
df = pd.read_csv("forecast_2027_all_cities.csv")

# 2. Connect to your MySQL database
# (Tip: you can replace these with os.getenv() from your .env file)
conn = mysql.connector.connect(
    host="localhost",
    user="root",          
    password="yash",  
    database="weather_pipeline"
)
cursor = conn.cursor()

# 3. Prepare the INSERT query
# ON DUPLICATE KEY UPDATE prevents errors if you run this script twice
query = """
INSERT INTO yearly_forecasts_2027 (city, forecast_date, predicted_temp, lower_bound, upper_bound)
VALUES (%s, %s, %s, %s, %s)
ON DUPLICATE KEY UPDATE
    predicted_temp = VALUES(predicted_temp),
    lower_bound = VALUES(lower_bound),
    upper_bound = VALUES(upper_bound)
"""

# 4. Convert DataFrame rows to a list of tuples and insert all at once
rows = [
    (
        row["city"],
        row["date"],
        round(float(row["predicted_temp"]), 2),
        round(float(row["lower_bound"]), 2),
        round(float(row["upper_bound"]), 2),
    )
    for _, row in df.iterrows()
]

cursor.executemany(query, rows)
conn.commit()

print(f"Successfully loaded {cursor.rowcount} rows into yearly_forecasts_2027!")

cursor.close()
conn.close()
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from backend.export_service import (
    export_weather_csv,
    export_air_quality_csv
)
from backend.database import get_db_connection
from backend.analytics_service import (
    get_historical_readings,
    get_air_quality_forecast_history,
    get_city_air_quality_comparison
)
from backend.accuracy_service import get_forecast_accuracy
from backend.insights_service import generate_insights

from backend.location_service import (
    fetch_location_weather,
    fetch_location_air_quality,
    fetch_location_weather_forecast,
    fetch_location_air_forecast,
    get_location_name
)

app = Flask(
    __name__,
    template_folder="../frontend/templates",
    static_folder="../frontend/static"
)

CORS(app)


# -----------------------------------
# HOME
# -----------------------------------
import os
from flask import Flask, render_template, jsonify

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "frontend", "templates"),
    static_folder=os.path.join(BASE_DIR, "frontend", "static"),
)

@app.route("/")
def home():
    return render_template("index.html")

# Keep the status check on a separate route if you want
@app.route("/api/health")
def health():
    return jsonify({"message": "Weather and Air Quality Pipeline API", "status": "Running"})
# -----------------------------------
# DASHBOARD
# -----------------------------------

@app.route("/dashboard")
def dashboard():

    return render_template("index.html")


# -----------------------------------
# LIVE WEATHER + AIR QUALITY + INSIGHTS
# -----------------------------------

@app.route("/api/location-data")
def location_data():

    try:

        latitude = float(request.args.get("lat"))
        longitude = float(request.args.get("lon"))

        if not (-90 <= latitude <= 90):
            return jsonify({"error": "Invalid latitude"}), 400

        if not (-180 <= longitude <= 180):
            return jsonify({"error": "Invalid longitude"}), 400

        weather = fetch_location_weather(latitude, longitude)

        air_quality = fetch_location_air_quality(latitude, longitude)

        insights = generate_insights(
            weather.get("current", {}),
            air_quality.get("current", {})
        )

        return jsonify({

            "coordinates": {
                "latitude": latitude,
                "longitude": longitude
            },

            "weather": weather.get("current", {}),

            "air_quality": air_quality.get("current", {}),

            "insights": insights

        })

    except (TypeError, ValueError):

        return jsonify({
            "error": "Please provide valid latitude and longitude."
        }), 400

    except Exception as error:

        return jsonify({
            "error": "Unable to fetch location data.",
            "details": str(error)
        }), 502


# -----------------------------------
# REVERSE GEOCODING
# -----------------------------------

@app.route("/api/reverse-geocode")
def reverse_geocode():

    try:

        latitude = float(request.args.get("lat"))
        longitude = float(request.args.get("lon"))

        if not (-90 <= latitude <= 90):
            return jsonify({"error": "Invalid latitude"}), 400

        if not (-180 <= longitude <= 180):
            return jsonify({"error": "Invalid longitude"}), 400

        location = get_location_name(latitude, longitude)

        return jsonify({
            "coordinates": {
                "latitude": latitude,
                "longitude": longitude
            },
            "location": location
        })

    except (TypeError, ValueError):

        return jsonify({
            "error": "Please provide valid latitude and longitude."
        }), 400

    except Exception as error:

        return jsonify({
            "error": "Unable to identify this location.",
            "details": str(error)
        }), 502


# -----------------------------------
# CITIES FROM MYSQL
# -----------------------------------

@app.route("/api/cities")
def get_cities():

    conn = None
    cursor = None

    try:

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("""
            SELECT id, name, latitude, longitude
            FROM cities
            ORDER BY name
        """)

        cities = cursor.fetchall()

        return jsonify({
            "count": len(cities),
            "cities": cities
        })

    except Exception as error:

        return jsonify({
            "error": "Unable to fetch cities.",
            "details": str(error)
        }), 500

    finally:

        if cursor:
            cursor.close()

        if conn and conn.is_connected():
            conn.close()


# -----------------------------------
# WEATHER + AIR QUALITY FORECAST
# -----------------------------------

@app.route("/api/forecast")
def get_forecast():

    try:

        latitude = float(request.args.get("lat"))
        longitude = float(request.args.get("lon"))

        if not (-90 <= latitude <= 90):
            return jsonify({"error": "Invalid latitude"}), 400

        if not (-180 <= longitude <= 180):
            return jsonify({"error": "Invalid longitude"}), 400

        weather = fetch_location_weather_forecast(
            latitude,
            longitude
        )

        air_quality = fetch_location_air_forecast(
            latitude,
            longitude
        )

        return jsonify({

            "coordinates": {
                "latitude": latitude,
                "longitude": longitude
            },

            "weather_forecast": {
                "hourly": weather.get("hourly", {}),
                "daily": weather.get("daily", {})
            },

            "air_quality_forecast": {
                "hourly": air_quality.get("hourly", {})
            }

        })

    except (TypeError, ValueError):

        return jsonify({
            "error": "Please provide valid latitude and longitude."
        }), 400

    except Exception as error:

        return jsonify({
            "error": "Unable to fetch forecast.",
            "details": str(error)
        }), 502


# -----------------------------------
# HISTORICAL WEATHER ANALYTICS
# -----------------------------------

@app.route("/api/analytics/<int:city_id>")
def city_analytics(city_id):

    try:

        records = get_historical_readings(city_id)

        return jsonify({

            "city_id": city_id,

            "total_records": len(records),

            "historical_data": records

        })

    except Exception as error:

        return jsonify({
            "error": "Unable to fetch historical analytics.",
            "details": str(error)
        }), 500

@app.route("/api/analytics/air-quality/<int:city_id>")
def air_quality_analytics(city_id):

    try:
        records = get_air_quality_forecast_history(city_id)

        for record in records:
            for key, value in record.items():
                if hasattr(value, "isoformat"):
                    record[key] = value.isoformat()

        return jsonify({
            "success": True,
            "forecast_data": records
        })

    except Exception as error:
        return jsonify({
            "success": False,
            "error": str(error)
        }), 500


@app.route("/api/analytics/city-comparison")
def city_air_quality_comparison():

    try:
        records = get_city_air_quality_comparison()

        for record in records:
            for key, value in record.items():
                if hasattr(value, "isoformat"):
                    record[key] = value.isoformat()

        return jsonify({
            "success": True,
            "comparison": records
        })

    except Exception as error:
        return jsonify({
            "success": False,
            "error": str(error)
        }), 500
# -----------------------------------
# FORECAST ACCURACY (MAE + RMSE)
# -----------------------------------

@app.route("/api/accuracy/<int:city_id>")
def city_accuracy(city_id):

    try:

        results = get_forecast_accuracy(city_id)

        return jsonify({

            "city_id": city_id,

            "total_evaluations": len(results),

            "reference_source": "ERA5",

            "accuracy_results": results

        })

    except Exception as error:

        return jsonify({
            "error": "Unable to fetch forecast accuracy.",
            "details": str(error)
        }), 500

@app.route("/api/export/weather/<int:city_id>")
def export_weather(city_id):
    return export_weather_csv(city_id)


@app.route("/api/export/air-quality/<int:city_id>")
def export_air_quality(city_id):
    return export_air_quality_csv(city_id)

from flask import jsonify

@app.route("/api/forecast-2027/<city>")
def get_forecast_2027(city):
    conn = get_db_connection()  # Replace with your existing DB connection function
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT 
            DATE_FORMAT(forecast_date, '%Y-%m-%d') AS date,
            predicted_temp,
            lower_bound,
            upper_bound
        FROM yearly_forecasts_2027
        WHERE city = %s
        ORDER BY forecast_date ASC
    """
    cursor.execute(query, (city,))
    rows = cursor.fetchall()

    cursor.close()
    conn.close()
    return jsonify(rows)


# -----------------------------------
# RUN FLASK SERVER
# -----------------------------------



if __name__ == "__main__":

    app.run(
        debug=True,
        port=5000
    )
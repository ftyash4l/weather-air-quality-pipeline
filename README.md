# CLIMATRIX
### Weather & Air Quality Intelligence Platform

**Collect. Process. Analyse. Understand.**

CLIMATRIX is an automated environmental data intelligence platform that collects, validates, transforms and stores weather and air quality data through an hourly ETL pipeline.

It provides environmental monitoring, historical trend analysis, multi-city comparisons, interactive location-based exploration and forecast reliability evaluation using statistical metrics such as MAE and RMSE.

## Key Features

- **Automated ETL Pipeline:** Scheduled extraction, validation, transformation and loading of environmental data.
- **Weather Monitoring:** Current weather conditions and forecast visualisation.
- **Air Quality Monitoring:** AQI, PM2.5 and PM10 information.
- **Historical Analytics:** Visualisation of historical environmental trends.
- **Multi-City Comparison:** Compare environmental conditions across configured cities.
- **Interactive Map:** Explore weather and air quality information at selected coordinates.
- **Forecast Reliability:** Evaluate forecast performance using MAE and RMSE against ERA5 reanalysis reference data.
- **Data Export:** Download available weather and air quality datasets as CSV files.
- **Pipeline Automation:** Hourly execution using APScheduler.
- **MySQL Storage:** Store raw API responses, forecast snapshots and reference data.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend | Flask |
| Database | MySQL |
| ETL Automation | APScheduler |
| Data Source | Open-Meteo APIs |
| Frontend | HTML, CSS, JavaScript |
| Charts | Chart.js |
| Interactive Maps | Leaflet.js |
| Data Processing | Pandas, NumPy |

## System Architecture

CLIMATRIX follows an ETL-based architecture:

1. **Extraction:** Collect weather and air quality data from Open-Meteo.
2. **Validation:** Check incoming API responses and required data fields.
3. **Transformation:** Convert API responses into structured records.
4. **Loading:** Store processed data and forecast snapshots in MySQL.
5. **Scheduling:** Execute the pipeline automatically at hourly intervals.
6. **Analytics:** Generate historical comparisons and forecast reliability metrics.
7. **Visualisation:** Present results through an interactive Flask dashboard.

## Configured Cities

The platform currently supports:

- Navi Mumbai
- Delhi
- Bengaluru
- Chennai
- Kolkata

## Forecast Reliability Evaluation

CLIMATRIX evaluates stored forecasts against ERA5 reanalysis reference data.

The statistical metrics include:

- **MAE (Mean Absolute Error):** Measures the average absolute difference between predicted and reference values.
- **RMSE (Root Mean Square Error):** Measures prediction errors while giving greater weight to larger errors.

These metrics help assess forecast performance over the evaluated period.

## Installation and Setup

### Prerequisites

- Python 3
- MySQL Server
- MySQL Workbench (recommended)
- Git
- Visual Studio Code (recommended)

### 1. Clone the repository

```bash
git clone https://github.com/ftyash4l/weather-air-quality-pipeline.git
```

### 2. Open the project directory

```bash
cd weather-air-quality-pipeline
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

If the project contains `requirements.txt`, run:

```bash
pip install -r requirements.txt
```

Otherwise, install the dependencies listed in the project's dependency configuration.

### 5. Configure the database

- Start MySQL Server.
- Create the `weather_pipeline` database.
- Import the appropriate database schema and seed data.
- Configure your database credentials using the project's environment configuration.

Do not upload your actual `.env` file or database passwords to GitHub.

### 6. Start the Flask application

From the project root:

```bash
python -m backend.app
```

Open the dashboard:

```text
http://127.0.0.1:5000/dashboard
```

### 7. Start the automated ETL scheduler

Open a separate terminal, activate the virtual environment and run:

```bash
python -m scheduler.run_scheduler
```

Keep the scheduler process running for hourly automated collection.

## Project Structure

The project is organised into separate modules for data extraction, transformation, loading, pipeline execution, scheduling, backend services and frontend presentation.

Refer to the actual project directories for the complete folder structure.

## Data Sources

CLIMATRIX uses Open-Meteo APIs for weather and air quality data. ERA5 reanalysis data is used as a reference dataset for forecast reliability evaluation.

The platform presents provider-supplied model and forecast data; it does not operate its own meteorological forecasting model.

## Future Scope

- Expand the number of supported cities.
- Add advanced data-quality monitoring.
- Improve pipeline health monitoring and reporting.
- Extend historical analytics and forecasting evaluation.
- Deploy the application to a cloud environment.

## Author

Developed as an MCA academic project.

**CLIMATRIX – Weather & Air Quality Intelligence Platform**

*Collect. Process. Analyse. Understand.*
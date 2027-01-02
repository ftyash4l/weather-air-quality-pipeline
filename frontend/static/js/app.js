// =============================================
// WEATHERIQ - MAIN JAVASCRIPT
// =============================================

const API_BASE = "";

let currentCityId = 1;
let currentLatitude = 19.03;
let currentLongitude = 73.03;

let temperatureChart = null;
let historicalAqiChart = null;
let historicalPmChart = null;
let cityComparisonChart = null;
let weatherMap = null;
let mapMarker = null;

let mapRequestTimer = null;
let latestMapRequest = 0;

let latestGeocodeRequest = 0;
let lastGeocodeRequestTime = 0;
let pinnedLocationName = null;

const reverseGeocodeCache = new Map();


// =============================================
// HELPER FUNCTIONS
// =============================================

function getElement(id) {
    return document.getElementById(id);
}


function formatValue(value, suffix = "") {
    if (value === null || value === undefined) {
        return "--";
    }

    return `${value}${suffix}`;
}


function getWeatherDescription(code) {

    const descriptions = {
        0: "Clear sky",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing rime fog",
        51: "Light drizzle",
        53: "Moderate drizzle",
        55: "Dense drizzle",
        61: "Slight rain",
        63: "Moderate rain",
        65: "Heavy rain",
        71: "Slight snowfall",
        73: "Moderate snowfall",
        75: "Heavy snowfall",
        80: "Rain showers",
        81: "Moderate rain showers",
        82: "Violent rain showers",
        95: "Thunderstorm"
    };

    return descriptions[code] || "Weather condition unavailable";
}


function getWeatherIcon(code) {

    if (code === 0 || code === 1) {
        return "fa-sun";
    }

    if (code === 2 || code === 3) {
        return "fa-cloud-sun";
    }

    if (code === 45 || code === 48) {
        return "fa-smog";
    }

    if (code >= 51 && code <= 67) {
        return "fa-cloud-rain";
    }

    if (code >= 71 && code <= 77) {
        return "fa-snowflake";
    }

    if (code >= 80 && code <= 82) {
        return "fa-cloud-showers-heavy";
    }

    if (code >= 95) {
        return "fa-cloud-bolt";
    }

    return "fa-cloud";
}


function getAqiCategory(aqi) {

    if (aqi === null || aqi === undefined) {
        return "Unavailable";
    }

    if (aqi <= 50) return "Good";
    if (aqi <= 100) return "Moderate";
    if (aqi <= 150) return "Unhealthy for Sensitive Groups";
    if (aqi <= 200) return "Unhealthy";
    if (aqi <= 300) return "Very Unhealthy";

    return "Hazardous";
}


// =============================================
// FETCH LIVE WEATHER DATA
// =============================================

async function loadWeatherData(latitude, longitude) {

    try {

        getElement("last-updated").textContent = "Fetching live data...";

        const response = await fetch(
            `${API_BASE}/api/location-data?lat=${latitude}&lon=${longitude}`
        );

        if (!response.ok) {
            throw new Error("Unable to fetch weather data");
        }

        const data = await response.json();

        displayWeather(data);

        return data;

    } catch (error) {

        console.error("Weather error:", error);

        getElement("last-updated").textContent = "Unable to update data";

        return null;
    }
}


// =============================================
// DISPLAY CURRENT WEATHER
// =============================================

function displayWeather(data) {

    const weather = data.weather || {};
    const air = data.air_quality || {};

    const code = weather.weather_code;

    getElement("temperature").textContent =
        formatValue(weather.temperature_2m, "°");

    getElement("feels-like").textContent =
        formatValue(weather.apparent_temperature, "°C");

    getElement("humidity").textContent =
        formatValue(weather.relative_humidity_2m, "%");

    getElement("wind-speed").textContent =
        formatValue(weather.wind_speed_10m, " km/h");

    getElement("precipitation").textContent =
        formatValue(weather.precipitation, " mm");

    getElement("weather-description").textContent =
        getWeatherDescription(code);

    getElement("pm25").textContent =
        formatValue(air.pm2_5);

    getElement("pm10").textContent =
        formatValue(air.pm10);

    getElement("ozone").textContent =
        formatValue(air.ozone);

    getElement("aqi-value").textContent =
        formatValue(air.us_aqi);

    getElement("aqi-category").textContent =
        getAqiCategory(air.us_aqi);

    const aqi = air.us_aqi;

    const progress = getElement("aqi-progress-bar");

    if (aqi !== undefined && aqi !== null) {

        progress.style.width =
            `${Math.min(aqi / 3.01, 100)}%`;

        if (aqi <= 50) {
            progress.style.background = "#34d399";
        } else if (aqi <= 100) {
            progress.style.background = "#facc15";
        } else if (aqi <= 150) {
            progress.style.background = "#fb923c";
        } else if (aqi <= 200) {
            progress.style.background = "#f87171";
        } else {
            progress.style.background = "#a78bfa";
        }

    } else {
        progress.style.width = "0%";
    }

    getElement("aqi-description").textContent =
        aqi !== undefined && aqi !== null
            ? `Current US AQI: ${aqi}. Category: ${getAqiCategory(aqi)}.`
            : "Air quality data unavailable.";

    const icon = getElement("weather-description")
        .parentElement
        .parentElement
        .querySelector(".weather-icon i");

    if (icon) {
        icon.className = `fa-solid ${getWeatherIcon(code)}`;
    }

    const now = new Date();

    getElement("last-updated").textContent =
        "Updated: " + now.toLocaleTimeString();

    displayInsights(data.insights);

    if (typeof updateActivityIndices === "function") {
        updateActivityIndices({
            temp: weather.temperature_2m,
            humidity: weather.relative_humidity_2m,
            wind: weather.wind_speed_10m,
            rain: weather.precipitation,
            aqi: air.us_aqi
        });
    }

}


// =============================================
// DISPLAY WEATHER INSIGHTS
// =============================================

function displayInsights(insightsData) {

    const container = getElement("insights-container");

    container.innerHTML = "";

    if (!insightsData || !insightsData.insights ||
        insightsData.insights.length === 0) {

        container.innerHTML =
            "<p>No insights available.</p>";

        return;
    }

    insightsData.insights.forEach(message => {

        const item = document.createElement("div");

        item.className = "insight-item";

        const icon = document.createElement("i");
        icon.className = "fa-solid fa-circle-info";

        const text = document.createElement("span");
        text.textContent = message;

        item.appendChild(icon);
        item.appendChild(text);

        container.appendChild(item);

    });
}


// =============================================
// LOAD CITIES FROM MYSQL
// =============================================

async function loadCities() {

    try {

        const response = await fetch("/api/cities");

        if (!response.ok) {
            throw new Error("Unable to load cities");
        }

        const data = await response.json();

        console.log("Cities loaded:", data.cities);

        const searchInput = getElement("location-search");

        searchInput.setAttribute(
            "list",
            "city-suggestions"
        );

        const datalist = document.createElement("datalist");

        datalist.id = "city-suggestions";

        data.cities.forEach(city => {

            const option = document.createElement("option");

            option.value = city.name;

            datalist.appendChild(option);

        });

        searchInput.parentElement.appendChild(datalist);

        return data.cities;

    } catch (error) {

        console.error("City loading error:", error);

        return [];

    }
}


// =============================================
// CITY SEARCH
// =============================================

async function searchCity() {

    const query = getElement("location-search")
        .value.trim().toLowerCase();

    if (!query) {
        alert("Please enter a city name.");
        return;
    }

    const response = await fetch("/api/cities");

    const data = await response.json();

    const city = data.cities.find(
        item => item.name.toLowerCase() === query
    );

    if (!city) {

        alert(
            "City not found in the configured city list. " +
            "Use the interactive map to explore other locations."
        );

        return;
    }

    currentCityId = city.id;
    currentLatitude = city.latitude;
    currentLongitude = city.longitude;

    getElement("location-name").textContent =
        city.name;

    if (weatherMap) {

        weatherMap.setView(
            [city.latitude, city.longitude],
            10
        );

        if (mapMarker) {
            mapMarker.setLatLng([
                city.latitude,
                city.longitude
            ]);
        }
    }

    await loadWeatherData(
        city.latitude,
        city.longitude
    );

    await loadForecast(
        city.latitude,
        city.longitude
    );

    await loadAnalytics(city.id);

    await loadAccuracy(city.id);
}


// =============================================
// WEATHER FORECAST
// =============================================

async function loadForecast(latitude, longitude) {

    try {

        const response = await fetch(
            `/api/forecast?lat=${latitude}&lon=${longitude}`
        );

        if (!response.ok) {
            throw new Error("Forecast request failed");
        }

       const data = await response.json();

        displayForecast(data.weather_forecast.daily);

        displayAirQualityForecast(
        data.air_quality_forecast.hourly
);
    } catch (error) {

        console.error("Forecast error:", error);

        getElement("daily-forecast").textContent =
            "Unable to load forecast.";

    }
}


function displayForecast(daily) {

    const container = getElement("daily-forecast");

    container.innerHTML = "";

    if (!daily || !daily.time) {
        container.textContent = "Forecast unavailable.";
        return;
    }

    daily.time.forEach((date, index) => {

        const day = document.createElement("div");

        day.className = "forecast-day";

        const dateLabel = new Date(
            date + "T12:00:00"
        ).toLocaleDateString("en-IN", {
            weekday: "short",
            day: "numeric"
        });

        const icon = getWeatherIcon(
            daily.weather_code[index]
        );

        const maxTemp = daily.temperature_2m_max[index];
        const minTemp = daily.temperature_2m_min[index];

        day.innerHTML = `
            <p>${dateLabel}</p>

            <i class="fa-solid ${icon}"></i>

            <strong>${maxTemp ?? "--"}°C</strong>

            <span>${minTemp ?? "--"}°C</span>
        `;

        container.appendChild(day);

    });

}

// =============================================
// AIR QUALITY FORECAST
// =============================================

let aqiChart = null;

function displayAirQualityForecast(hourly) {

    if (!hourly || !hourly.time || !hourly.us_aqi) {
        getElement("air-forecast-note").textContent =
            "Air quality forecast is currently unavailable.";
        return;
    }

    const times = hourly.time.slice(0, 24);
    const aqiValues = hourly.us_aqi.slice(0, 24);

    const pm25Values = hourly.pm2_5 || [];
    const pm10Values = hourly.pm10 || [];

    // Find the first available forecast values.

    const firstAQI = aqiValues.find(v => v !== null && v !== undefined);
    const firstPM25 = pm25Values.find(v => v !== null && v !== undefined);
    const firstPM10 = pm10Values.find(v => v !== null && v !== undefined);

    getElement("forecast-aqi").textContent =
        firstAQI ?? "--";

    getElement("forecast-aqi-category").textContent =
        firstAQI !== undefined
            ? getAqiCategory(firstAQI)
            : "Unavailable";

    getElement("forecast-pm25").textContent =
        firstPM25 ?? "--";

    getElement("forecast-pm10").textContent =
        firstPM10 ?? "--";

    // Prepare chart labels.

    const labels = times.map(time =>
        new Date(time).toLocaleTimeString("en-IN", {
            hour: "2-digit",
            minute: "2-digit"
        })
    );

    // Destroy previous chart before creating another.

    const ctx = getElement("aqi-chart");

    if (aqiChart) {
        aqiChart.destroy();
    }

    aqiChart = new Chart(ctx, {

        type: "line",

        data: {

            labels: labels,

            datasets: [{

                label: "US AQI",

                data: aqiValues,

                borderColor: "#38bdf8",

                backgroundColor: "rgba(56,189,248,0.12)",

                fill: true,

                tension: 0.4,

                pointRadius: 3,

                spanGaps: true

            }]

        },

        options: {

            responsive: true,

            maintainAspectRatio: false,

            plugins: {

                legend: {
                    labels: {
                        color: "#cbd5e1"
                    }
                }

            },

            scales: {

                x: {
                    ticks: {
                        color: "#91a0b7",
                        maxTicksLimit: 8
                    },
                    grid: {
                        color: "#24344d"
                    }
                },

                y: {
                    beginAtZero: true,
                    ticks: {
                        color: "#91a0b7"
                    },
                    grid: {
                        color: "#24344d"
                    }
                }

            }

        }

    });

    // Generate a simple forecast summary.

    const validAQI = aqiValues.filter(
        value => value !== null && value !== undefined
    );

    if (validAQI.length > 0) {

        const maximumAQI = Math.max(...validAQI);
        const minimumAQI = Math.min(...validAQI);

        getElement("air-forecast-note").textContent =
            `Over the next 24 hours, forecast AQI ranges from ` +
            `${minimumAQI} to ${maximumAQI}. ` +
            `The highest predicted category is ${getAqiCategory(maximumAQI)}.`;

    } else {

        getElement("air-forecast-note").textContent =
            "No valid AQI forecast values available.";

    }

}
// =============================================
// HISTORICAL ANALYTICS
// =============================================

async function loadAnalytics(cityId) {

    try {

        const [weatherResponse, airResponse, cityResponse] =
            await Promise.all([

                fetch(`/api/analytics/${cityId}`),

                fetch(`/api/analytics/air-quality/${cityId}`),

                fetch(`/api/analytics/city-comparison`)

            ]);

        if (!weatherResponse.ok ||
            !airResponse.ok ||
            !cityResponse.ok) {

            throw new Error("Analytics API request failed");

        }

        const weatherData = await weatherResponse.json();

        const airData = await airResponse.json();

        const cityData = await cityResponse.json();


        // Existing historical temperature chart

        displayAnalytics(weatherData.historical_data);


        // Air quality forecast charts

        displayAirAnalytics(airData.forecast_data);


        // City comparison chart

        displayCityComparison(cityData.comparison);


    } catch (error) {

        console.error("Analytics error:", error);

    }

}


function displayAnalytics(records) {

    const ctx = getElement("temperature-chart");

    if (temperatureChart) {
        temperatureChart.destroy();
    }

    if (!records || records.length === 0) {

        const context = ctx.getContext("2d");

        context.clearRect(0, 0, ctx.width, ctx.height);

        return;
    }

    const sortedRecords = [...records].reverse();

    const labels = sortedRecords.map(record => {

        return new Date(record.observed_at)
            .toLocaleString("en-IN", {
                day: "numeric",
                month: "short",
                hour: "2-digit",
                minute: "2-digit"
            });

    });

    const temperatures = sortedRecords.map(
        record => record.temperature_c
    );

    temperatureChart = new Chart(ctx, {

        type: "line",

        data: {

            labels: labels,

            datasets: [{

                label: "Temperature (°C)",

                data: temperatures,

                borderColor: "#38bdf8",

                backgroundColor: "rgba(56,189,248,0.12)",

                fill: true,

                tension: 0.4,

                pointRadius: 2

            }]

        },

        options: {

            responsive: true,

            maintainAspectRatio: false,

            plugins: {

                legend: {
                    labels: {
                        color: "#cbd5e1"
                    }
                }

            },

            scales: {

                x: {
                    ticks: {
                        color: "#91a0b7",
                        maxTicksLimit: 8
                    },

                    grid: {
                        color: "#24344d"
                    }
                },

                y: {
                    ticks: {
                        color: "#91a0b7"
                    },

                    grid: {
                        color: "#24344d"
                    }
                }

            }

        }

    });

}
// =============================================
// AIR QUALITY ANALYTICS
// =============================================

function displayAirAnalytics(records) {

    if (historicalAqiChart) {
        historicalAqiChart.destroy();
    }

    if (historicalPmChart) {
        historicalPmChart.destroy();
    }


    if (!records || records.length === 0) {

        console.warn("No stored air quality forecast records.");

        return;

    }


    // Sort records by target timestamp

    const sortedRecords = [...records].reverse();


    const labels = sortedRecords.map(record => {

        return new Date(record.target_at)
            .toLocaleString("en-IN", {

                day: "numeric",
                month: "short",
                hour: "2-digit",
                minute: "2-digit"

            });

    });


    const aqiValues = sortedRecords.map(
        record => record.us_aqi
    );

    const pm25Values = sortedRecords.map(
        record => record.pm2_5
    );

    const pm10Values = sortedRecords.map(
        record => record.pm10
    );


    // AQI chart

    historicalAqiChart = new Chart(
        getElement("historical-aqi-chart"),
        {

            type: "line",

            data: {

                labels: labels,

                datasets: [{

                    label: "US AQI",

                    data: aqiValues,

                    borderColor: "#38bdf8",

                    backgroundColor: "rgba(56,189,248,0.12)",

                    fill: true,

                    tension: 0.35,

                    spanGaps: true

                }]

            },

            options: getAnalyticsChartOptions()

        }

    );


    // PM2.5 and PM10 chart

    historicalPmChart = new Chart(
        getElement("historical-pm-chart"),
        {

            type: "line",

            data: {

                labels: labels,

                datasets: [

                    {

                        label: "PM2.5",

                        data: pm25Values,

                        borderColor: "#f59e0b",

                        tension: 0.35,

                        spanGaps: true

                    },

                    {

                        label: "PM10",

                        data: pm10Values,

                        borderColor: "#a78bfa",

                        tension: 0.35,

                        spanGaps: true

                    }

                ]

            },

            options: getAnalyticsChartOptions()

        }

    );

}


// =============================================
// CITY COMPARISON
// =============================================

function displayCityComparison(records) {

    if (cityComparisonChart) {

        cityComparisonChart.destroy();

    }


    if (!records || records.length === 0) {

        console.warn("No city comparison data available.");

        return;

    }


    const labels = records.map(
        record => record.city_name
    );

    const values = records.map(
        record => record.us_aqi
    );


    cityComparisonChart = new Chart(
        getElement("city-comparison-chart"),
        {

            type: "bar",

            data: {

                labels: labels,

                datasets: [{

                    label: "US AQI",

                    data: values,

                    backgroundColor: "#38bdf8",

                    borderRadius: 6

                }]

            },

            options: {

                ...getAnalyticsChartOptions(),

                indexAxis: "y",

                scales: {

                    x: {

                        beginAtZero: true,

                        ticks: {
                            color: "#91a0b7"
                        },

                        grid: {
                            color: "#24344d"
                        }

                    },

                    y: {

                        ticks: {
                            color: "#cbd5e1"
                        },

                        grid: {
                            color: "#24344d"
                        }

                    }

                }

            }

        }

    );

}


// =============================================
// COMMON ANALYTICS CHART OPTIONS
// =============================================

function getAnalyticsChartOptions() {

    return {

        responsive: true,

        maintainAspectRatio: false,

        interaction: {

            intersect: false,

            mode: "index"

        },

        plugins: {

            legend: {

                labels: {

                    color: "#cbd5e1"

                }

            }

        },

        scales: {

            x: {

                ticks: {

                    color: "#91a0b7",

                    maxTicksLimit: 8

                },

                grid: {

                    color: "#24344d"

                }

            },

            y: {

                beginAtZero: true,

                ticks: {

                    color: "#91a0b7"

                },

                grid: {

                    color: "#24344d"

                }

            }

        }

    };

}

// =============================================
// FORECAST ACCURACY
// =============================================

async function loadAccuracy(cityId) {

    try {

        const response = await fetch(
            `/api/accuracy/${cityId}`
        );

        if (!response.ok) {
            throw new Error("Accuracy request failed");
        }

        const data = await response.json();

        displayAccuracy(data.accuracy_results);

    } catch (error) {

        console.error("Accuracy error:", error);

        getElement("accuracy-results").textContent =
            "Unable to load accuracy results.";

    }

}


function displayAccuracy(results) {

    const container = getElement("accuracy-results");

    if (!results || results.length === 0) {

        container.innerHTML =
            "<p>No forecast accuracy results available.</p>";

        return;
    }

    const table = document.createElement("table");

    table.className = "accuracy-table";

    table.innerHTML = `
        <thead>
            <tr>
                <th>Parameter</th>
                <th>MAE</th>
                <th>RMSE</th>
                <th>Records</th>
                <th>Reference</th>
            </tr>
        </thead>
        <tbody></tbody>
    `;

    const tbody = table.querySelector("tbody");

    results.forEach(result => {

        const row = document.createElement("tr");

        const values = [
            result.parameter_name,
            result.mae,
            result.rmse,
            result.matched_records,
            result.reference_source
        ];

        values.forEach(value => {

            const cell = document.createElement("td");

            cell.textContent = value ?? "--";

            row.appendChild(cell);

        });

        tbody.appendChild(row);

    });

    container.innerHTML = "";

    container.appendChild(table);

}


// =============================================
// INTERACTIVE MAP
// =============================================

// =============================================
// INTERACTIVE MAP
// =============================================

function initializeMap() {

    weatherMap = L.map("weather-map").setView(
        [19.03, 73.03],
        10
    );

    L.tileLayer(
        "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
        {
            attribution:
                '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
            maxZoom: 19
        }
    ).addTo(weatherMap);

    mapMarker = L.marker(
        [19.03, 73.03]
    ).addTo(weatherMap);

    mapMarker.bindPopup("Navi Mumbai");

    // CURSOR MOVEMENT

    weatherMap.on("mousemove", function(event) {

        const latitude = event.latlng.lat;
        const longitude = event.latlng.lng;

        clearTimeout(mapRequestTimer);

        mapRequestTimer = setTimeout(() => {

            fetchMapData(latitude, longitude, false);

        }, 700);

    });


    // MAP CLICK - PIN LOCATION

    weatherMap.on("click", function(event) {

        const latitude = event.latlng.lat;
        const longitude = event.latlng.lng;

        pinnedLocationName = null;

        mapMarker.setLatLng([
            latitude,
            longitude
        ]);

        setPinnedPopup(
            "Identifying location...",
            latitude,
            longitude
        );

        getElement("location-name").textContent =
            "Identifying location...";

        fetchMapData(latitude, longitude, true);

        // Identify the locality only after clicking.
        fetchPinnedLocationName(latitude, longitude);

    });

}
// =============================================
// REVERSE GEOCODING
// =============================================

function setPinnedPopup(locationName, latitude, longitude) {

    const popupContent = document.createElement("div");

    const name = document.createElement("strong");
    name.textContent = locationName;

    const coordinates = document.createElement("div");

    coordinates.textContent =
        `${latitude.toFixed(4)}, ${longitude.toFixed(4)}`;

    popupContent.appendChild(name);
    popupContent.appendChild(coordinates);

    mapMarker.bindPopup(popupContent).openPopup();
}


async function fetchPinnedLocationName(latitude, longitude) {

    const requestId = ++latestGeocodeRequest;

    const cacheKey =
        `${latitude.toFixed(4)},${longitude.toFixed(4)}`;

    try {

        let location;

        // Check cache first.

        if (reverseGeocodeCache.has(cacheKey)) {

            location = reverseGeocodeCache.get(cacheKey);

        } else {

            // Respect Nominatim's public usage limit.

            const elapsed = Date.now() - lastGeocodeRequestTime;

            const waitTime = Math.max(0, 1100 - elapsed);

            if (waitTime > 0) {

                await new Promise(resolve =>
                    setTimeout(resolve, waitTime)
                );

            }

            // Ignore outdated requests.

            if (requestId !== latestGeocodeRequest) {
                return;
            }

            lastGeocodeRequestTime = Date.now();

            const response = await fetch(
                `/api/reverse-geocode?lat=${latitude}&lon=${longitude}`
            );

            if (!response.ok) {
                throw new Error("Reverse geocoding failed");
            }

            const data = await response.json();

            location = data.location || {};

            reverseGeocodeCache.set(cacheKey, location);

        }

        if (requestId !== latestGeocodeRequest) {
            return;
        }

        const locality =
            location.name ||
            location.city ||
            location.display_name ||
            "Unknown location";

        const locationParts = [
            locality,
            location.state,
            location.country
        ].filter(Boolean);

        const displayName = [...new Set(locationParts)].join(", ");

        pinnedLocationName = displayName;

        getElement("location-name").textContent =
            displayName;

        getElement("map-location-name").textContent =
            `Location: ${displayName}`;

        setPinnedPopup(
            displayName,
            latitude,
            longitude
        );

    } catch (error) {

        console.error("Reverse geocoding error:", error);

        if (requestId === latestGeocodeRequest) {

            getElement("location-name").textContent =
                `Pinned location (${latitude.toFixed(4)}, ${longitude.toFixed(4)})`;

            setPinnedPopup(
                "Pinned location",
                latitude,
                longitude
            );

        }

    }

}
// =============================================
// FETCH MAP WEATHER DATA
// =============================================

async function fetchMapData(latitude, longitude, pinned) {

    const requestId = ++latestMapRequest;

    const loading = getElement("map-loading");

// Show loading indicator only when user pins a location.
    if (pinned) {
    loading.style.display = "block";
    }

    try {

        const response = await fetch(
            `/api/location-data?lat=${latitude}&lon=${longitude}`
        );

        if (!response.ok) {
            throw new Error("Map request failed");
        }

        const data = await response.json();

        // Ignore older responses if a newer request has started

        if (requestId !== latestMapRequest) {
            return;
        }

        displayMapData(data, latitude, longitude);

        if (pinned) {

            currentLatitude = latitude;
            currentLongitude = longitude;

            getElement("location-name").textContent =
                `Pinned location (${latitude.toFixed(3)}, ${longitude.toFixed(3)})`;

        }

    } catch (error) {

        console.error("Map data error:", error);

    } finally {

        if (requestId === latestMapRequest) {
            loading.style.display = "none";
        }

    }

}


// =============================================
// DISPLAY MAP DATA
// =============================================

function displayMapData(data, latitude, longitude) {

    const weather = data.weather || {};
    const air = data.air_quality || {};

    const card = getElement("map-data-card");

    card.style.display = "block";

    getElement("map-location-name").textContent =
    pinnedLocationName
        ? `Location: ${pinnedLocationName}`
        : `Location: ${latitude.toFixed(4)}, ${longitude.toFixed(4)}`;

    getElement("map-temperature").textContent =
        formatValue(weather.temperature_2m, "°C");

    getElement("map-aqi").textContent =
        formatValue(air.us_aqi);

    getElement("map-humidity").textContent =
        formatValue(weather.relative_humidity_2m, "%");

    getElement("map-pm25").textContent =
        formatValue(air.pm2_5);

    const messages = data.insights?.insights || [];

    getElement("map-insight").textContent =
        messages.length > 0
            ? messages.join(" ")
            : "No additional insights available.";

}


// =============================================
// REFRESH DASHBOARD
// =============================================

async function refreshDashboard() {

    await loadWeatherData(
        currentLatitude,
        currentLongitude
    );

    await loadForecast(
        currentLatitude,
        currentLongitude
    );

    await loadAnalytics(currentCityId);

    await loadAccuracy(currentCityId);

}


// =============================================
// INITIALIZE APPLICATION
// =============================================

document.addEventListener("DOMContentLoaded", async function() {

    console.log("WeatherIQ initialized.");

    // Load city data

    await loadCities();

    // Initialize map

    initializeMap();

    // Load initial weather

    await loadWeatherData(
        currentLatitude,
        currentLongitude
    );

    // Load forecast

    await loadForecast(
        currentLatitude,
        currentLongitude
    );

    // Load historical analytics

    await loadAnalytics(currentCityId);

    // Load forecast reliability

    await loadAccuracy(currentCityId);


    // Search button

    getElement("search-btn").addEventListener(
        "click",
        searchCity
    );


    // Enter key for city search

    getElement("location-search").addEventListener(
        "keydown",
        function(event) {

            if (event.key === "Enter") {
                searchCity();
            }

        }
    );


    // Refresh button

    getElement("refresh-btn").addEventListener(
        "click",
        refreshDashboard
    );


    console.log("WeatherIQ dashboard loaded successfully.");

});

// =============================================
// DATA EXPORT
// =============================================

function exportData(type) {

    const cityId = document.getElementById("export-city").value;

    const url = `/api/export/${type}/${cityId}`;

    window.location.href = url;

}

let forecast2027ChartInstance = null;

async function loadForecast2027Chart(city) {
  try {
    const response = await fetch(`/api/forecast-2027/${encodeURIComponent(city)}`);
    const data = await response.json();

    if (!data || data.length === 0) {
      console.warn(`No 2027 forecast data found for ${city}`);
      return;
    }

    const labels = data.map(row => row.date);
    const predicted = data.map(row => row.predicted_temp);
    const lowerBound = data.map(row => row.lower_bound);
    const upperBound = data.map(row => row.upper_bound);

    const ctx = document.getElementById("forecast2027Chart").getContext("2d");
    
    // Destroy previous chart instance when switching cities
    if (forecast2027ChartInstance) {
      forecast2027ChartInstance.destroy();
    }

    forecast2027ChartInstance = new Chart(ctx, {
      type: "line",
      data: {
        labels: labels,
        datasets: [
          {
            label: "Lower Bound (°C)",
            data: lowerBound,
            borderColor: "rgba(30, 215, 96, 0.25)",
            borderDash: [4, 4],
            borderWidth: 1,
            pointRadius: 0,
            fill: false,
            tension: 0.3
          },
          {
            label: "Upper Bound (°C)",
            data: upperBound,
            borderColor: "rgba(30, 215, 96, 0.25)",
            backgroundColor: "rgba(30, 215, 96, 0.14)", // Shaded confidence band
            borderDash: [4, 4],
            borderWidth: 1,
            pointRadius: 0,
            fill: "-1", // Fills down to the previous dataset (Lower Bound)
            tension: 0.3
          },
          {
            label: "Predicted Temp (°C)",
            data: predicted,
            borderColor: "#1DB954",
            borderWidth: 2,
            pointRadius: 0,
            fill: false,
            tension: 0.3
          }
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        interaction: {
          mode: "index",
          intersect: false
        },
        plugins: {
          legend: {
            labels: { color: "#e0e0e0" }
          },
          tooltip: {
            callbacks: {
              label: (context) => `${context.dataset.label}: ${context.parsed.y.toFixed(1)}°C`
            }
          }
        },
        scales: {
          x: {
            ticks: {
              color: "#a0a0a0",
              maxTicksLimit: 12 // Shows roughly one label per month
            },
            grid: { color: "rgba(255,255,255,0.06)" }
          },
          y: {
            ticks: {
              color: "#a0a0a0",
              callback: (val) => `${val}°C`
            },
            grid: { color: "rgba(255,255,255,0.06)" }
          }
        }
      }
    });
  } catch (err) {
    console.error("Error loading 2027 forecast:", err);
  }
}

function updateActivityIndices({ temp = 30, humidity = 30, wind = 7, rain = 0, aqi = 150 }) {
  const set = (id, label, color) => {
    const el = document.getElementById(id);
    if (!el) return;
    el.textContent = label;
    el.style.color = color;
  };

  // Outdoor activities
  if (aqi > 150 || rain > 2) set("idxOutdoor", "Poor", "#f87171");
  else if (aqi > 100 || temp > 35) set("idxOutdoor", "Fair", "#fbbf24");
  else set("idxOutdoor", "Good", "#34d399");

  // Stargazing
  if (aqi > 120 || rain > 0) set("idxStargazing", "Poor", "#f87171");
  else set("idxStargazing", "Good", "#34d399");

  // Fishing
  if (wind > 20 || rain > 2) set("idxFishing", "Poor", "#f87171");
  else if (wind > 12) set("idxFishing", "Fair", "#fbbf24");
  else set("idxFishing", "Good", "#34d399");

  // Sailing
  if (wind > 25 || rain > 3) set("idxSailing", "Poor", "#f87171");
  else if (wind >= 8 && wind <= 20) set("idxSailing", "Good", "#34d399");
  else set("idxSailing", "Fair", "#fbbf24");

  // Cold risk
  if (temp < 20 && humidity > 65) set("idxCold", "Likely", "#f87171");
  else if (temp < 24) set("idxCold", "Moderate", "#fbbf24");
  else set("idxCold", "Unlikely", "#34d399");

  // Mosquito activity
  if (temp >= 24 && humidity >= 65) set("idxMosquito", "High", "#f87171");
  else if (temp >= 20 && humidity >= 45) set("idxMosquito", "Moderate", "#fbbf24");
  else set("idxMosquito", "Low", "#34d399");
}

function updateSunArc(sunriseStr = "07:13", sunsetStr = "18:11") {
  const toMin = (t) => {
    const [h, m] = t.split(":").map(Number);
    return h * 60 + m;
  };
  const now = new Date();
  const cur = now.getHours() * 60 + now.getMinutes();
  const start = toMin(sunriseStr);
  const end = toMin(sunsetStr);
  const p = Math.max(0, Math.min(1, (cur - start) / (end - start)));

  // Quadratic bezier point along M(20,95) Q(150,-10) (280,95)
  const t = p;
  const x = (1 - t) * (1 - t) * 20 + 2 * (1 - t) * t * 150 + t * t * 280;
  const y = (1 - t) * (1 - t) * 95 + 2 * (1 - t) * t * -10 + t * t * 95;

  const dot = document.getElementById("sunDot");
  const arc = document.getElementById("sunProgressArc");
  if (dot) { dot.setAttribute("cx", x); dot.setAttribute("cy", y); }
  if (arc) { arc.setAttribute("stroke-dashoffset", 300 * (1 - p)); }
}

const cityCoords = {
  "Navi Mumbai": { lat: 19.0330, lon: 73.0297 },
  "Delhi":       { lat: 28.6139, lon: 77.2090 },
  "Bengaluru":   { lat: 12.9716, lon: 77.5946 },
  "Chennai":     { lat: 13.0827, lon: 80.2707 },
  "Kolkata":     { lat: 22.5726, lon: 88.3639 }
};

function formatTime12h(time24) {
  const [hStr, mStr] = time24.split(":");
  let h = parseInt(hStr, 10);
  const ampm = h >= 12 ? "PM" : "AM";
  h = h % 12 || 12;
  return `${String(h).padStart(2, "0")}:${mStr} ${ampm}`;
}

async function fetchSunriseSunset(city) {
  const coords = cityCoords[city];
  if (!coords) return;

  try {
    const url = `https://api.open-meteo.com/v1/forecast?latitude=${coords.lat}&longitude=${coords.lon}&daily=sunrise,sunset&timezone=Asia%2FKolkata`;
    const res = await fetch(url);
    const json = await res.json();

    const sunrise24 = json.daily.sunrise[0].split("T")[1].slice(0, 5);
    const sunset24  = json.daily.sunset[0].split("T")[1].slice(0, 5);

    const srEl = document.getElementById("sunriseTime");
    const ssEl = document.getElementById("sunsetTime");
    if (srEl) srEl.textContent = formatTime12h(sunrise24);
    if (ssEl) ssEl.textContent = formatTime12h(sunset24);

    updateSunArc(sunrise24, sunset24);
  } catch (err) {
    console.error("Failed to fetch sunrise/sunset:", err);
  }
}

// Single combined startup block
document.addEventListener("DOMContentLoaded", () => {
  // 1. Live Sunrise & Sunset (top dropdown + Search button)
  const cityDropdown = document.getElementById("location-search");
  const searchBtn = document.getElementById("search-btn");

  if (cityDropdown) {
    fetchSunriseSunset(cityDropdown.value);
    cityDropdown.addEventListener("change", (e) => {
      fetchSunriseSunset(e.target.value);
    });
  }

  if (searchBtn && cityDropdown) {
    searchBtn.addEventListener("click", () => {
      fetchSunriseSunset(cityDropdown.value);
    });
  }

  // 2. 2027 Seasonal Forecast Chart (bottom dropdown)
  const citySelect = document.getElementById("forecastCitySelect");
  if (citySelect) {
    loadForecast2027Chart(citySelect.value);
    citySelect.addEventListener("change", (e) => {
      loadForecast2027Chart(e.target.value);
    });
  }
});

// 3. Highlight active sidebar item on click
  const menuItems = document.querySelectorAll(".sidebar-menu .menu-item");
  menuItems.forEach((item) => {
    item.addEventListener("click", () => {
      menuItems.forEach((el) => el.classList.remove("active"));
      item.classList.add("active");
    });
  });
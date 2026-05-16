from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import requests
from datetime import datetime
from config import CITY_FILES, CITY_COORDS, API_KEY

app = Flask(__name__)
CORS(app)
@app.route("/")
def home():
    return "Climate Anomaly Detection API is running"

def get_monthly_avg(city):
    df = pd.read_csv(CITY_FILES[city])
    df['date_time'] = pd.to_datetime(df['date_time'])
    df['year'] = df['date_time'].dt.year
    df['month'] = df['date_time'].dt.month

    monthly = df.groupby(['year', 'month'])['tempC'].mean().reset_index()
    return monthly

def get_today_temp(city):
    lat, lon = CITY_COORDS[city]
    url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"
    res = requests.get(url).json()
    return res['main']['temp']

@app.route("/analyze", methods=["POST"])
def analyze():
    city = request.json['city']
    current_month = datetime.now().month

    monthly = get_monthly_avg(city)
    month_data = monthly[monthly['month'] == current_month]

    historical_avg = round(month_data['tempC'].mean(), 2)
    today_temp = round(get_today_temp(city), 2)

    diff = round(today_temp - historical_avg, 2)

    if diff > 2:
        status = "Abnormally High"
        explanation = f"Temperature is {diff}°C higher than normal for this month."
    elif diff < -2:
        status = "Abnormally Low"
        explanation = f"Temperature is {abs(diff)}°C lower than normal for this month."
    else:
        status = "Normal"
        explanation = "Temperature is within the normal range for this month."

    return jsonify({
        "city": city,
        "today_temp": today_temp,
        "historical_avg": historical_avg,
        "status": status,
        "explanation": explanation,
        "graph": {
            "years": month_data['year'].tolist(),
            "temps": month_data['tempC'].round(2).tolist()
        }
    })

if __name__ == "__main__":
    app.run(debug=True)






from utils.helper import safe_get

def get_trip_weather(lat: float, lon: float, start_date: str, end_date: str):
    data = safe_get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": lat,
            "longitude": lon,
            "start_date": start_date,
            "end_date": end_date,
            "daily": (
                "weather_code,"
                "temperature_2m_max,"
                "temperature_2m_min,"
                "precipitation_sum"
            ),
            "timezone": "auto"
        }
    )

    if not data:
        return None
    
    daily = data["daily"]

    summary = []

    for i in range(len(daily["time"])):
        summary.append(
            {
                "date":
                daily["time"][i],

                "max_temp":
                daily["temperature_2m_max"][i],

                "min_temp":
                daily["temperature_2m_min"][i],

                "rain":
                daily["precipitation_sum"][i]
            }
        )
    return summary
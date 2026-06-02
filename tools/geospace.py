from utils.helper import safe_get

def geocode_city(city: str):

    data = safe_get(
        "https://nominatim.openstreetmap.org/search",
        params={
            "q": city,
            "format": "json",
            "limit": 1
        },
        headers={
            "User-Agent": "TravelPlanner"
        }
    )

    if not data:
        return None

    lat = float(data[0]["lat"])
    lon = float(data[0]["lon"])

    reverse = safe_get(
        "https://nominatim.openstreetmap.org/reverse",
        params={
            "lat": lat,
            "lon": lon,
            "format": "json"
        },
        headers={
            "User-Agent": "TravelPlanner"
        }
    )

    return {
        "country_code": reverse["address"]["country_code"].upper(),
        "latitude": lat,
        "longitude": lon
    }
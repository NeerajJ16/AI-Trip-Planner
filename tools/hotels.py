import requests


def get_hotels(
    lat: float,
    lon: float,
    radius: int = 10000
):

    query = f"""
[out:json];
(
  node["tourism"="hotel"](around:{radius},{lat},{lon});
  way["tourism"="hotel"](around:{radius},{lat},{lon});
  relation["tourism"="hotel"](around:{radius},{lat},{lon});
);
out center;
"""

    response = requests.post(
        "https://overpass-api.de/api/interpreter",
        data=query,
        headers={
            "User-Agent": "TravelPlanner"
        },
        timeout=30
    )

    response.raise_for_status()

    data = response.json()

    hotels = []

    for item in data.get(
        "elements",
        []
    ):

        tags = item.get(
            "tags",
            {}
        )

        name = tags.get(
            "name"
        )

        if name:

            hotels.append(
                {
                    "name": name
                }
            )

    return hotels[:10]
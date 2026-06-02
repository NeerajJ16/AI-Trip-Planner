import requests


def get_attractions(
    lat: float,
    lon: float,
    radius: int = 15000
):

    query = f"""
    [out:json];
    (
      node["tourism"="attraction"](around:{radius},{lat},{lon});
      node["tourism"="museum"](around:{radius},{lat},{lon});
      node["tourism"="viewpoint"](around:{radius},{lat},{lon});
      node["historic"](around:{radius},{lat},{lon});
      node["leisure"="park"](around:{radius},{lat},{lon});
    );
    out;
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

    attractions = []

    for item in data.get(
        "elements",
        []
    ):

        tags = item.get(
            "tags",
            {}
        )

        name = tags.get("name")

        if name:

            attractions.append(
                {
                    "name": name,
                    "type": (
                        tags.get("tourism")
                        or tags.get("historic")
                        or tags.get("leisure")
                    )
                }
            )

    return attractions[:20]
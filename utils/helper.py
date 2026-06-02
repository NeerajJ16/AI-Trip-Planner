import requests


def safe_get(url: str, params: dict = {}, headers: dict = {}) -> dict | None:
    try:
        r = requests.get(url, params=params, headers=headers, timeout=10)
        r.raise_for_status()
        return r.json()
    except Exception as e:
        print(f"  [API ERROR] {e}")
        return None
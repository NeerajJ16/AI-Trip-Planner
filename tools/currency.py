from utils.helper import safe_get

def get_currency(country_code):
     url = f"https://restcountries.com/v3.1/alpha/{country_code}"
     data = safe_get(url)

     if not data:
         return None
     currencies = data[0]["currencies"]

     return list(currencies.keys())[0]
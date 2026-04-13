import requests

API_KEY = "votre_cle_api"
VILLE = "Dakar"
URL = "http://api.openweathermap.org/data/2.5/weather"

params = {
    "q": VILLE,
    "appid": API_KEY,
    "units": "metric",
    "lang": "fr"
}

response = requests.get(URL, params=params)

if response.status_code == 200:
    data = response.json()
    print("Ville:", VILLE)
    print("Température:", data["main"]["temp"])
    print("Description:", data["weather"][0]["description"])
else:
    print("Erreur API")
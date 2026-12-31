import requests

def rechercher_meteo(nom_ville):
    """Cherche les coordonnées d'une ville puis sa météo actuelle via Open-Meteo."""
    try:
        # 1. Trouver la latitude et longitude de la ville
        url_geo = f"https://open-meteo.com{nom_ville}&count=1&language=fr&format=json"
        rep_geo = requests.get(url_geo, timeout=5)
        rep_geo.raise_for_status()
        donnees_geo = rep_geo.json()

        if "results" not in donnees_geo or len(donnees_geo["results"]) == 0:
            return None, f"Erreur : la ville '{nom_ville}' est introuvable."

        ville = donnees_geo["results"][0]
        lat = ville["latitude"]
        lon = ville["longitude"]
        nom_officiel = ville["name"]
        pays = ville.get("country", "Inconnu")
url_meteo = f"https://open-meteo.com{lat}&longitude={lon}&current_weather=true"

        # 2. Récupérer la météo actuelle avec les coordonnées
        url_meteo = f"https://open-meteo.com{lat}&longitude={lon}&current_weather=true"
        rep_meteo = requests.get(url_meteo, timeout=5)
        rep_meteo.raise_for_status()
        donnees_meteo = rep_meteo.json()

        meteo_actuelle = donnees_meteo["current_weather"]

        resultat = {
            "nom": nom_officiel,
            "pays": pays,
            "latitude": lat,
            "longitude": lon,
            "temperature": meteo_actuelle["temperature"],
            "vent_kmh": meteo_actuelle["windspeed"]
        }
        return resultat, None

    except requests.exceptions.ConnectionError:
        return None, "Erreur : pas de connexion Internet."
    except requests.exceptions.Timeout:
        return None, "Erreur : l'API met trop de temps à répondre."
    except Exception as e:
        return None, f"Erreur inattendue : {e}"

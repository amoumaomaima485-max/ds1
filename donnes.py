import json
import os

FICHIER_DONNEES = "data.json"

def charger_donnees():
    """Lit les données depuis data.json. Retourne une liste vide si le fichier n'existe pas."""
    if not os.path.exists(FICHIER_DONNEES):
        return []
    try:
        with open(FICHIER_DONNEES, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []

def sauvegarder_donnees(liste_villes):
    """Enregistre la liste des villes dans data.json."""
    with open(FICHIER_DONNEES, "w", encoding="utf-8") as f:
        json.dump(liste_villes, f, indent=4, ensure_ascii=False)

def ajouter_ville(ville_info):
    """Ajoute une ville sauvegardée si elle n'existe pas déjà, sinon la met à jour."""
    donnees = charger_donnees()
    donnees = [v for v in donnees if v["nom"].lower() != ville_info["nom"].lower()]
    donnees.append(ville_info)
    sauvegarder_donnees(donnees)

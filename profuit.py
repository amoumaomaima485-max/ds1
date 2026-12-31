from api import rechercher_meteo
from donnees import charger_donnees, ajouter_ville

def afficher_menu():
    print("\n=== MÉTÉO FAVORIS (v1) ===")
    print("1. Rechercher et sauvegarder une ville")
    print("2. Afficher mes villes sauvegardées (data.json)")
    print("3. Quitter")

def main():
    while True:
        afficher_menu()
        choix = input("Votre choix (1-3) : ").strip()

        if choix == "1":
            ville = input("Entrez le nom d'une ville (ex: Tunis, Mahdia, Paris) : ").strip()
            if not ville:
                print("Erreur : veuillez entrer un nom valide.")
                continue

            print("Recherche en cours...")
            resultat, erreur = rechercher_meteo(ville)

            if erreur:
                print(erreur)
            else:
                print(f"\nRésultat : {resultat['nom']} ({resultat['pays']})")
                print(f"Température : {resultat['temperature']}°C | Vent : {resultat['vent_kmh']} km/h")
                ajouter_ville(resultat)
                print("-> Enregistré dans data.json !")

        elif choix == "2":
            villes = charger_donnees()
            if not villes:
                print("\nAucune ville enregistrée pour le moment.")
            else:
                print("\n--- Villes sauvegardées ---")
                for v in villes:
                    print(f"- {v['nom']} ({v['pays']}) : {v['temperature']}°C, vent {v['vent_kmh']} km/h")

        elif choix == "3":
            print("Au revoir !")
            break
        else:
            print("Choix invalide. Tapez 1, 2 ou 3.")

if __name__ == "__main__":
    main()

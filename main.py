from api import rechercher_pays_api
from storage import charger_donnees, ajouter_pays_collection

def afficher_pays(pays):
    """Affiche proprement les détails d'un pays."""
    print(f"  - {pays['nom']} | Capitale : {pays['capitale']} | Région : {pays['region']} | Population : {pays['population']:,}".replace(",", " "))

def menu_principal():
    collection = charger_donnees()
    print(f"=== Gestionnaire de Collection de Pays ({len(collection)} pays en mémoire) ===")

    while True:
        print("\nQue voulez-vous faire ?")
        print("1. Ajouter un pays (recherche sur Internet)")
        print("2. Afficher ma collection enregistrée")
        print("3. Rechercher un pays dans ma collection")
        print("4. Quitter")

        choix = input("Votre choix (1-4) : ").strip()

        if choix == "1":
            nom = input("Entrez le nom du pays (en anglais, ex: Tunisia, France, Japan) : ").strip()
            infos = rechercher_pays_api(nom)
            if infos:
                print("\nPays trouvé :")
                afficher_pays(infos)
                if ajouter_pays_collection(collection, infos):
                    print("-> Pays ajouté et sauvegardé avec succès !")

        elif choix == "2":
            if not collection:
                print("\nVotre collection est vide pour le moment.")
            else:
                print(f"\n--- Votre collection ({len(collection)} pays) ---")
                for pays in collection:
                    afficher_pays(pays)

        elif choix == "3":
            terme = input("Nom du pays à chercher dans votre collection : ").strip().lower()
            resultats = [p for p in collection if terme in p["nom"].lower()]
            if resultats:
                print(f"\n{len(resultats)} résultat(s) trouvé(s) :")
                for p in resultats:
                    afficher_pays(p)
            else:
                print("Aucun pays correspondant dans votre collection.")

        elif choix == "4":
            print("Sauvegarde terminée. À bientôt !")
            break

        else:
            print("Choix invalide, veuillez entrer un chiffre entre 1 et 4.")

if __name__ == "__main__":
    menu_principal()

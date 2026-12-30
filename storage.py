import json
import os

FICHIER_DONNEES = "pays.json"

def charger_donnees(nom_fichier=FICHIER_DONNEES):
    """
    Charge la liste des pays depuis le fichier JSON.
    Retourne une liste vide si le fichier n'existe pas encore ou est corrompu.
    """
    if not os.path.exists(nom_fichier):
        return []

    try:
        with open(nom_fichier, "r", encoding="utf-8") as fichier:
            donnees = json.load(fichier)
            if isinstance(donnees, list):
                return donnees
            return []
    except (json.JSONDecodeError, OSError) as e:
        print(f"Attention : Impossible de lire {nom_fichier} ({e}). Création d'une nouvelle liste.")
        return []

def sauvegarder_donnees(collection, nom_fichier=FICHIER_DONNEES):
    """
    Enregistre la liste des pays dans le fichier JSON avec une indentation lisible.
    """
    try:
        with open(nom_fichier, "w", encoding="utf-8") as fichier:
            json.dump(collection, fichier, ensure_ascii=False, indent=4)
        return True
    except OSError as e:
        print(f"Erreur lors de la sauvegarde dans {nom_fichier} : {e}")
        return False

def ajouter_pays_collection(collection, nouveau_pays, nom_fichier=FICHIER_DONNEES):
    """
    Ajoute un pays à la collection s'il n'y est pas déjà, puis sauvegarde.
    """
    for pays in collection:
        if pays["nom"].lower() == nouveau_pays["nom"].lower():
            print(f"Le pays '{nouveau_pays['nom']}' est déjà dans votre collection.")
            return False

    collection.append(nouveau_pays)
    sauvegarder_donnees(collection, nom_fichier)
    return True


if __name__ == "__main__":
    test_liste = charger_donnees("test_pays.json")
    exemple = {"nom": "Tunisia", "capitale": "Tunis", "region": "Africa", "population": 11818618}
    ajouter_pays_collection(test_liste, exemple)
    print("Contenu chargé :", charger_donnees("test_pays.json"))

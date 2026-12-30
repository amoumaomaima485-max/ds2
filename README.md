# Gestionnaire de Collection de Pays (Console Python)

Application en ligne de commande permettant d'interroger une API publique en temps réel pour récupérer des informations sur des pays (capitale, région, population), de les sauvegarder localement au format JSON et de consulter sa collection hors ligne.

## Structure du projet
* **`api.py`** : Interroge l'API publique *APICountries* (`https://apicountries.com`) et gère les erreurs réseau ou pays introuvables.
* **`storage.py`** : Gère la lecture et l'écriture des données dans le fichier local `pays.json` (avec prévention des doublons).
* **`main.py`** : Point d'entrée principal proposant le menu interactif en console.
* **`pays.json`** : Fichier de sauvegarde contenant la collection des pays enregistrés.

## Installation et exécution

1. **Installer la dépendance requise :**
   ```bash
   pip install requests
   ```

2. **Lancer l'application :**
   ```bash
   python main.py
   ```

## Fonctionnalités disponibles
1. **Ajouter un pays :** Recherche un pays en ligne et l'ajoute à la collection locale.
2. **Afficher la collection :** Liste tous les pays déjà sauvegardés dans `pays.json`.
3. **Rechercher dans la collection :** Filtre les pays enregistrés par nom.
4. **Quitter :** Ferme proprement l'application.

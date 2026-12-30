import requests

def rechercher_pays_api(nom_pays):
    """
    Interroge l'API APICountries pour récupérer les infos d'un pays.
    Retourne un dictionnaire propre si trouvé, ou None en cas d'erreur.
    """
    if not nom_pays or not nom_pays.strip():
        print("Erreur : Le nom du pays ne peut pas être vide.")
        return None

    url = "https://www.apicountries.com/name/" + nom_pays.strip()

    try:
        reponse = requests.get(url, timeout=5)

        if reponse.status_code == 404:
            print(f"Pays '{nom_pays}' introuvable.")
            return None

        reponse.raise_for_status()
        donnees = reponse.json()

        if not isinstance(donnees, list) or len(donnees) == 0:
            print(f"Pays '{nom_pays}' introuvable.")
            return None

        pays_data = donnees[0]

        # Gère à la fois le format texte simple et le format dictionnaire/liste
        nom_val = pays_data.get("name", "Inconnu")
        if isinstance(nom_val, dict):
            nom_val = nom_val.get("common", "Inconnu")

        cap_val = pays_data.get("capital", "Aucune")
        if isinstance(cap_val, list):
            cap_val = cap_val[0] if cap_val else "Aucune"

        pays_propre = {
            "nom": nom_val,
            "capitale": cap_val,
            "region": pays_data.get("region", "Inconnue"),
            "population": pays_data.get("population", 0)
        }
        return pays_propre

    except requests.exceptions.ConnectionError:
        print("Erreur réseau : Impossible de se connecter à Internet.")
    except requests.exceptions.Timeout:
        print("Erreur réseau : La requête a pris trop de temps.")
    except requests.exceptions.RequestException as e:
        print(f"Erreur lors de la requête API : {e}")
    except (KeyError, IndexError, ValueError, TypeError):
        print("Erreur : Format de réponse inattendu de l'API.")

    return None


if __name__ == "__main__":
    print(rechercher_pays_api("Tunisia"))
    print(rechercher_pays_api("PaysImaginaire123"))

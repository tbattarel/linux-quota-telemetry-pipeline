import csv
from datetime import datetime

def csvToDict(fichier: str) -> dict[str, list[list]]:
    """
    Lit un fichier CSV et le transforme en dictionnaire avec clé utilisateur.
    Args:
        fichier (str): Chemin vers le fichier CSV.
    Returns:
        dict: Dictionnaire où chaque clé est un utilisateur et chaque valeur une liste de données associées.
    """
    dictionnaireResultat: dict[str, list[list]] = {}
    with open(fichier, newline="") as csvfile:
        datareader = csv.reader(csvfile, delimiter=",", quotechar='"')
        for ligne in datareader:
            cle = ligne[1]  # Nom d'utilisateur
            # Si la clé n'existe pas, on l'ajoute
            if cle not in dictionnaireResultat:
                dictionnaireResultat[cle] = [[str(ligne[0]), int(ligne[2]), ligne[3]]]
            else:
                # Ajout des données à une clé existante
                dictionnaireResultat[cle].append([str(ligne[0]), int(ligne[2]), ligne[3]])
    return dictionnaireResultat

def dictToListe(dicoCSV: dict[str, list[list]]) -> list[list]:
    """
    Transforme un dictionnaire en une liste contenant toutes les valeurs.
    Args:
        dicoCSV (dict): Dictionnaire des données.
    Returns:
        list: Liste plate contenant toutes les valeurs.
    """
    res: list[list] = []
    for valeurs in dicoCSV.values():
        res.extend(valeurs)
    return res

def transposer(liste: list[list]) -> list[list]:
    """
    Réorganise une liste de listes pour grouper les données par colonne.
    Args:
        liste (list): Liste à réorganiser.
    Returns:
        list: Liste transposée.
    """
    listeTransposer: list[list] = [[] for _ in range(len(liste[0]))]
    for sousliste in liste:
        for i, valeur in enumerate(sousliste):
            listeTransposer[i].append(int(valeur))
    return listeTransposer

def obtenirDonneesParDuree(liste: list[list], duree: int) -> list[list]:
    """
    Extrait des données en fonction d'une durée spécifiée.
    Args:
        liste (list): Données avec timestamps.
        duree (int): Durée d'observation (en minutes).
    Returns:
        list: Sous-liste des données observées sur la durée.
    """
    d1 = datetime.fromtimestamp(int(liste[0][0]))
    d2 = datetime.fromtimestamp(int(liste[1][0]))
    intervalle = int((d2 - d1).total_seconds() / 60)  # Intervalle en minutes
    return [liste[i] for i in range(0, len(liste), int(duree / intervalle))]

if __name__ == "__main__":
    # Test des fonctions avec un fichier CSV
    dico = csvToDict("../data/quota_report.csv")
    print(dico)
    print(transposer(dico['staff_3']))
    print(dictToListe(dico))

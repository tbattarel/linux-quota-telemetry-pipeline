from recupdata import *
def plusGrandeAugmentation(valeurs: list[list[int]]) -> tuple[float, int]:
    """!
    calcule la plus grande augmentation de taille lors de la période d’évaluation retournée sous forme d’un couple (augmentation, timestamp).
    @param valeurs List les valeurs successives de taille d'un fichier et son timestamp
    @returns tuple qui contient la valeur de l'augmentationMax et le timestamp (augmentationMax, timestamp).
    """
    # Les deux listes séparées : timestamps et valeurs
    sous_liste_1 = valeurs[0]  # Contient les timestamps
    sous_liste_2 = valeurs[1]  # Contient les valeurs associées

    augMax: int = 0  # Plus grande augmentation
    tpsAug: int = 0  # Timestamp associé à l'augmentation

    # Parcourt les valeurs pour détecter la plus grande augmentation
    for i in range(1, len(sous_liste_2)):
        if sous_liste_2[i] > sous_liste_2[i - 1]:  # Vérifie une augmentation
            augMax = sous_liste_2[i] - sous_liste_2[i - 1]  # Calcule la différence
            tpsAug = sous_liste_1[i]  # Associe le timestamp

    return augMax, tpsAug

# ------------------- #
# Test de la fonction #
# ------------------- #

def valeurMin(valeur: list[int]) -> int:
    """
    Trouve la plus petite valeur dans une liste d'entiers.
    Args:
        valeur (list): Liste d'entiers.
    Returns:
        int: La plus petite valeur de la liste.
    """
    minval: int = valeur[0]  # Initialisation avec la première valeur
    for i in valeur:
        if i < minval:  # Vérifie si la valeur actuelle est plus petite
            minval = i  # Met à jour le minimum
    return minval

# ------------------- #
# Test de la fonction #
# ------------------- #

def valeurMoy(valeur: list[int]) -> float:
    """
    Calcule la moyenne des valeurs dans une liste.
    Args:
        valeur (list): Liste d'entiers.
    Returns:
        float: Moyenne des valeurs de la liste.
    """
    valmoy: float = 0  # Initialise la somme des valeurs
    for i in valeur:
        valmoy += i  # Ajoute chaque valeur à la somme
    return valmoy / len(valeur)  # Divise par le nombre d'éléments

# ------------------- #
# Test de la fonction #
# ------------------- #

def valMoyEveryone(valeur: dict, rang: int) -> tuple[list[int], list[str]]:
    """
    Calcule la moyenne d'une colonne donnée pour chaque utilisateur.
    Args:
        valeur (dict): Dictionnaire des utilisateurs et de leurs données.
        rang (int): Index de la colonne à utiliser pour le calcul.
    Returns:
        tuple: Moyennes des colonnes et noms des utilisateurs.
    """
    valmoy: float = 0  # Initialisation de la moyenne temporaire
    res: tuple[list[int], list[str]] = ([], [])  # Résultat avec moyennes et noms
    for utilisateur in valeur.keys():
        x = transposer(valeur[utilisateur])  # Transpose les données pour extraire les colonnes
        for valeur_colonne in x[rang]:
            valmoy += valeur_colonne  # Cumule les valeurs de la colonne
        valmoy = valmoy / len(x[rang])  # Calcule la moyenne
        res[0].append(valmoy)  # Ajoute la moyenne au résultat
        res[1].append(utilisateur)  # Ajoute le nom de l'utilisateur
        valmoy = 0  # Réinitialise pour le prochain utilisateur
    return res

# ------------------- #
# Test de la fonction #
# ------------------- #

def valeurMediane(valeurs: list[int]) -> float:
    """!
    Fonction qui calcule la valeur médiane d'une liste d'entiers.
    @param valeurs List la liste des valeurs
    @return int la valeur médiane
    """
    temp = sorted(valeurs)  # Trie les valeurs dans l'ordre croissant
    n: int = len(valeurs)
    if n % 2 == 0:  # Cas où le nombre d'éléments est pair
        mediane = (temp[n // 2 - 1] + temp[n // 2]) / 2  # Moyenne des deux valeurs centrales
    else:  # Cas où le nombre d'éléments est impair
        mediane = temp[n // 2]  # Prend la valeur centrale
    return mediane

# ------------------- #
# Test de la fonction #
# ------------------- #

def valeurVariance(valeurs: list[int]) -> float:
    """!
    Fonction qui calcule la variance d'une liste d'entiers.
    @param valeurs List la liste des valeurs
    @return float la variance
    """
    moyenne = valeurMoy(valeurs)  # Calcule la moyenne des valeurs
    variance = sum((i - moyenne) ** 2 for i in valeurs) / len(valeurs)  # Moyenne des écarts au carré
    return variance

# ------------------- #
# Test de la fonction #
# ------------------- #

def valeurEcartType(valeurs: list[int]) -> float:
    """!
    Fonction qui calcule l'écart type d'une liste d'entiers.
    @param valeurs List la liste des valeurs
    @return float l'écart type
    """
    return valeurVariance(valeurs) ** 0.5  # Racine carrée de la variance

# ------------------- #
# Test de la fonction #
# ------------------- #

def quartiles(valeurs: list[int]) -> list[float]:
    """!
    Fonction qui calcule les quartiles d'une liste d'entiers.
    @param valeurs List la liste des valeurs
    @return List la liste des quartiles
    """
    temp = sorted(valeurs)  # Trie les valeurs pour permettre le découpage
    n: int = len(valeurs)
    mediane = valeurMediane(temp)  # Calcule la médiane (Q2)
    q1 = valeurMediane(temp[:n // 2])  # Médiane de la première moitié (Q1)
    q3 = valeurMediane(temp[(n + 1) // 2:])  # Médiane de la seconde moitié (Q3)
    return [q1, mediane, q3]

# ------------------- #
# Test de la fonction #
# ------------------- #

def ratioStockage(valeur: dict, rang: int) -> list[list[float], list[str]]:
    """
    Calcule le ratio d'utilisation moyenne par rapport au quota pour chaque utilisateur.

    Args:
        valeur (dict): Dictionnaire des données au format {utilisateur: [[timestamp, utilisation, quota], ...]}.
        rang (int): Index de la colonne utilisée pour calculer la moyenne (1 = utilisation).

    Returns:
        list[list[float], list[str]]: Liste contenant deux sous-listes :
            - Première sous-liste : Ratios d'utilisation moyenne sur le quota.
            - Deuxième sous-liste : Noms des utilisateurs correspondants.
    """
    # Calcul de la moyenne d'utilisation pour chaque utilisateur
    moyennes: tuple[list[float], list[str]] = valMoyEveryone(valeur, rang)

    # Extraction des quotas pour chaque utilisateur
    quotas: list[list[int], list[str]] = [[], []]
    for utilisateur in moyennes[1]:
        quotas[1].append(utilisateur)  # Ajout du nom de l'utilisateur
        quotas[0].append(int(valeur[utilisateur][0][2]))  # Quota (colonne 2 de la première entrée)

    # Calcul des ratios (moyenne d'utilisation / quota) pour chaque utilisateur
    ratios: list[list[float], list[str]] = [[], []]
    for i in range(len(moyennes[0])):
        ratios[0].append(moyennes[0][i] / quotas[0][i])  # Ratio pour l'utilisateur
        ratios[1].append(moyennes[1][i])  # Nom de l'utilisateur

    return ratios



if __name__ == "__main__" :
    dico = csvToDict("../data/quota_report.csv")
    print(dico)
    print(valMoyEveryone(dico,1))
    print(ratioStockage(dico,1))

from statsGenerator import *
import matplotlib.pyplot as plt
import numpy as np


def affCamembertSimple(listeValeurs: list[float], listeLibelles: list[str], titre: str) -> None:
    """
    Affiche un graphique en camembert basé sur des données fournies.
    Args:
        listeValeurs (list[float]): Données numériques à représenter.
        listeLibelles (list[str]): Libellés associés aux données.
        titre (str): Titre du graphique.
    """
    fig1, ax1 = plt.subplots()
    ax1.pie(listeValeurs, labels=listeLibelles, autopct="%1.1f%%", normalize=True)
    # Affiche une légende décrivant chaque section du camembert
    ax1.legend(listeLibelles, title="Répartition", loc="center left", bbox_to_anchor=(1, 0.5, 0.5, 1))
    ax1.set_title(titre)
    plt.show()




def affErrorBarsAsymetriques(valeurs: list[float], bornes: list[list[float]], lib: list[str], titre: str) -> None:
    """Affiche un graphique en barres avec erreurs asymétriques."""
    if len(valeurs) != len(bornes) or len(valeurs) != len(lib):
        raise ValueError("Les listes 'valeurs', 'bornes' et 'lib' doivent avoir la même longueur.")

    erreurs_basses = [b[0] for b in bornes]  # Liste des erreurs basses pour chaque valeur
    erreurs_hautes = [b[1] for b in bornes]  # Liste des erreurs hautes pour chaque valeur
    x = range(len(valeurs))  # Positions des barres sur l'axe x


    plt.bar(x, valeurs, color='lightblue', edgecolor='black', label='Moyenne')  # Affichage des barres de moyenne
    plt.errorbar(x, valeurs, yerr=[erreurs_basses, erreurs_hautes], fmt='o', ecolor='red', capsize=5, capthick=2, linestyle='None', color='blue', label='Erreur (Ecart-type)')  # Ajout des barres d'erreur asymétriques
    plt.xticks(x, lib, rotation=45, ha="right")  # Ajout des étiquettes sous les barres, avec rotation
    plt.title(titre)  # Titre du graphique
    plt.xlabel('Catégories')  # Étiquette de l'axe x
    plt.ylabel('Valeurs en kb')  # Étiquette de l'axe y

    plt.legend()  # Ajout de la légende du graphique
    plt.tight_layout()  # Ajustement automatique de la mise en page
    plt.show()  # Affichage du graphique





def affPlot(x: list[str], y: list[float]) -> None:
    """Affiche une courbe de points avec des abscisses de type texte."""
    fig, ax = plt.subplots()
    ax.plot(y, marker='o', linestyle='-')  # On utilise la position des points comme abscisses par défaut

    # Positionne les étiquettes sur l'axe des abscisses
    plt.xticks(ticks=range(len(x)), labels=x, rotation=45, ha="right")

    plt.xlabel("Temps")
    plt.ylabel("Valeurs")
    plt.title(f"Évolution des valeurs de stockage de l'util. staff_3 au cours du temps")
    plt.tight_layout()
    plt.show()

def affBarRatioUtil(ratio: list[list[float], list[str]]) -> None:
    """
    Affiche un graphique en barres représentant le pourcentage d'utilisation du quota pour chaque utilisateur.

    Args:
        ratio (list[list[float], list[str]]):
            - Première sous-liste (list[float]): Ratios d'utilisation par utilisateur (entre 0 et 1).
            - Deuxième sous-liste (list[str]): Noms des utilisateurs correspondants.

    Returns:
        None
    """
    # Extraction des noms d'utilisateurs et des ratios d'utilisation en pourcentage
    utilisateurs = ratio[1]  # Liste des noms d'utilisateurs
    pourcentages = []  # Liste pour stocker les pourcentages d'utilisation
    for r in ratio[0]:
        pourcentages.append(min(r * 100, 100))  # Conversion des ratios en pourcentages, maximum 100%

    # Création du graphique en barres
    x_pos = np.arange(len(utilisateurs))  # Positions pour chaque barre
    plt.bar(x_pos, pourcentages, color='skyblue')  # Dessine les barres

    # Configuration du graphique
    plt.xlabel('Utilisateurs')  # Légende de l'axe X
    plt.ylabel('Utilisation (%)')  # Légende de l'axe Y
    plt.title('Pourcentage d\'utilisation du quota par utilisateur')  # Titre du graphique
    plt.xticks(x_pos, utilisateurs, rotation=45, ha='right')  # Noms des utilisateurs sur l'axe X

    # Affichage
    plt.tight_layout()  # Ajuste les marges pour éviter le chevauchement
    plt.show()

# ------------------- #
# Test de la fonction #
# ------------------- #


if __name__ == "__main__":
    # Chargement des données à partir d'un fichier CSV et conversion en dictionnaire
    dico = csvToDict("../data/quota_report.csv")
    listedico = dictToListe(dico)

    # Affiche la liste des données traitées
    print(listedico)

    # Exemple de transposition des données pour un utilisateur spécifique
    transposition_tao = transposer(dico["tao"])
    print(transposition_tao[1])

    # Calcule et affiche la moyenne pour tous les utilisateurs
    x = valMoyEveryone(dico, 1)
    affCamembertSimple(x[0], x[1], "Moy Taille User")

    # --- Graphe en barre écart-type ---#
    moyennes, noms = valMoyEveryone(dico, 1)  # Calcul des moyennes pour la colonne d'indice 1

    ecarts_types = []  # Initialisation pour stocker les écarts-types
    for nom in noms:
        ecart_type = valeurEcartType(transposer(dico[nom])[1])
        ecarts_types.append(ecart_type)

    bornes = []  # Création des bornes d'erreur symétriques
    for ecart in ecarts_types:
        bornes.append([ecart, ecart])

    affErrorBarsAsymetriques(moyennes, bornes, noms, "Graphique avec barres de moyennes et écarts-types")  # Affichage du graphique

    # --- Évolution du stockage de staff_3 au cours du temps ---#
    listeTailleStaff3 = transposer(dico["staff_3"])
    sous_liste_2 = listeTailleStaff3[1]
    sous_liste_1 = listeTailleStaff3[0]

    # Conversion des timestamps en heures et minutes
    heures_minutes = []
    for ts in sous_liste_1:
        heures_minutes.append(datetime.fromtimestamp(ts).strftime("%Hh%M"))

    affPlot(heures_minutes, sous_liste_2)


    affBarRatioUtil(ratioStockage(dico,1))
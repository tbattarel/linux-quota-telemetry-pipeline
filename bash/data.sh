#!/bin/bash
# Le script récupère des informations sur les quotas de disque et les enregistre dans un fichier CSV.

# Exécute la commande repquota sur la partition racine (/) et extrait les 10 dernières lignes.
# Ces lignes contiennent des informations sur les utilisateurs et leur utilisation du disque.
# On utilise une boucle `while` pour traiter chaque ligne individuellement.
# `/usr/sbin/repquota` : commande qui affiche les quotas disque pour une partition donnée.
# `tail -n 10` : prend uniquement les 10 dernières lignes des résultats de repquota.
# `read -r line` : lit chaque ligne pour traitement.
 /usr/sbin/repquota / | tail -n 10 | while read -r line
do
    # Extrait le nom de l'utilisateur ou du groupe.
    util=$(echo "$line" | awk '{print $1}')

    # Extrait la valeur utilisée (en blocs ou autres unités selon la configuration de quotas).
    use=$(echo "$line" | awk '{print $3}')

    # Extrait la valeur limite allouée.
    limit=$(echo "$line" | awk '{print $4}')

    # Récupère la date actuelle sous forme de timestamp Unix (nombre de secondes écoulées depuis le 1er janvier 1970).
    currentDate=$(date +"%s")

    # Vérifie que les valeurs extraites (util, use et limit) ne sont pas vides.
    if [[ -n "$util" && -n "$use" && -n "$limit" ]]; then
        # Ajoute une ligne contenant les données au fichier CSV.
        # Format : "timestamp,utilisateur,utilisation,limite"
        echo "$currentDate,$util,$use,$limit" >> /opt/quota-telemetry/data/quota_report.csv
    fi
done

# Affiche un message dans le terminal pour indiquer que le script a été exécuté.
echo $(date): script recup telemetrie exec

# Termine le script avec un code de retour 0, ce qui signifie qu'il s'est exécuté correctement.
exit 0


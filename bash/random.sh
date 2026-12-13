#!/bin/bash
usrnb=$(/usr/sbin/repquota -s / | tail -n 10 | wc -l )
usrnb=$(($usrnb - 2))
# Selection d'un utilisateur aléatoirement
nb=$((1 + RANDOM % $usrnb))
username=$(/usr/sbin/repquota -s / | tail -n 10 | head -n $nb | tail -1 | awk '{print $1}')
# récupération de son répertoire base
pathusr=$(cat /etc/passwd | grep $username | cut -d ':' -f 6)
# Selection d'une taille aléatoire avec au maximum 128K
size=$((RANDOM + RANDOM))
# Remise a zero de temp si déja existant afin que la taille fluctue
echo a > $pathusr/temp.txt
# boucle pour augmenter la taille du fichier temp.txt
while [ $size -gt 0 ]
do
	echo a >>  $pathusr/temp.txt
	size=$(($size - 1))
done
# l'user doit etre propietaire du fichier pour son quota
chown $username $pathusr/temp.txt
echo $(date): temp.txt in $username
exit 0

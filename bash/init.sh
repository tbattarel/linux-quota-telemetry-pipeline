#!/bin/bash

# Installer les quotas
apt install -y quota

# Remplacer fstab et remonter le système de fichiers
mv /opt/quota-telemetry/bash/fstab.example /etc/fstab
mount -o remount /

# Vérifier les quotas et les activer
quotacheck -ugm /
quotaon /

# Ajouter les groupes
groupadd ens
groupadd etudiant

# Ajouter les utilisateurs et définir leurs quotas
for usr in tao user_2 user_3 user_4 user_5
do
    useradd -m -b /home/etudiant -s /bin/bash -G etudiant $usr
    setquota -u $usr 100K 110K 0 0 /
done

for usr in staff_1 staff_2 staff_3
do
    useradd -m -b /home/ens -s /bin/bash -G ens $usr
    setquota -u $usr 200K 210K 0 0 /
done

# Donner les droits d'exécution aux scripts
chmod u+x /opt/quota-telemetry/bash/*.sh
#Ajout a du job a crontab
crontab -l > mycron
echo "* * * * * /opt/quota-telemetry/bash/data.sh >> /opt/quota-telemetry/data/logdata.txt 2>&1" >> mycron
echo "* * * * * /opt/quota-telemetry/bash/random.sh >> /opt/quota-telemetry/data/logdata.txt 2>&1" >> mycron
crontab mycron
rm mycron

exit 0

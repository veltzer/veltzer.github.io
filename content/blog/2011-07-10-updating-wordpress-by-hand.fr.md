+++
date = 2011-07-10
description = "La mise à jour en un clic exige que le serveur web puisse réécrire le code qu'il exécute. Mettre à jour à la main prend dix minutes et évite qu'un greffon piraté ne devienne une prise de contrôle."
slug = "updating-wordpress-by-hand"
title = "Mettre à jour WordPress à la main, parce que le bouton exige une brèche"

[taxonomies]
tags = ["wordpress", "sécurité", "auto-hébergement"]
+++

WordPress propose de se mettre à jour en un clic, et tous les guides de sécurité disent de le garder à jour. Les deux ont raison sur l'objectif. Le problème, c'est ce qu'exige le clic : le serveur web doit avoir le droit d'écraser le code qu'il exécute. J'ai déjà soutenu que [le serveur web ne devrait pas du tout pouvoir écrire dans le répertoire du blog](@/blog/2010-06-26-wordpress-and-unix-security.md), et je le pense toujours, ce qui laisse la question de la mise à jour. La réponse, c'est à la main, et cela prend dix minutes.

## Pourquoi le bouton est le problème

Pour que la mise à jour automatique fonctionne, l'utilisateur sous lequel tourne le serveur web, généralement `www-data`, doit posséder tous les fichiers PHP de l'installation ou pouvoir y écrire. Ce même utilisateur exécute chaque requête qui atteint le site. Il suffit donc d'un greffon exploitable, d'un formulaire de téléversement bogué, et l'attaquant est un utilisateur qui peut réécrire `wp-login.php`. La commodité du bouton de mise à jour et la capacité d'un attaquant à remplacer votre code sont une seule et même permission. **On ne peut pas avoir la première sans accorder la seconde.**

L'alternative que suggère WordPress est de lui donner des identifiants FTP pour qu'il écrive en votre nom. C'est un mot de passe de votre compte, stocké là où PHP peut le lire, sur une machine que vous essayez de protéger. Ce n'est pas une amélioration.

## La mise à jour manuelle

Les étapes supposent que le blog est dans `/var/www/blog`, appartient à root, est lisible par le serveur web, et que seul `wp-content/uploads` est accessible en écriture à `www-data`.

**Sauvegardez d'abord.** La base de données et les fichiers, à chaque fois, même pour la plus petite mise à jour :

```bash
mysqldump -u blog -p blog > ~/backup/blog-$(date +%F).sql
sudo tar czf ~/backup/blog-files-$(date +%F).tar.gz -C /var/www blog
```

**Récupérez et vérifiez la version.** WordPress publie une somme de contrôle MD5 à côté de chaque archive ; vérifiez-la avant de faire confiance au fichier :

```bash
cd /tmp
wget https://wordpress.org/latest.tar.gz
wget https://wordpress.org/latest.tar.gz.md5
md5sum -c latest.tar.gz.md5
tar xzf latest.tar.gz
```

**Mettez le site en mode maintenance.** Un fichier nommé `.maintenance` à la racine fait afficher à WordPress une page d'attente au lieu d'exécuter du code à moitié remplacé :

```bash
echo '<?php $upgrading = time(); ?>' | sudo tee /var/www/blog/.maintenance
```

**Remplacez le cœur, et seulement le cœur.** Tout ce qui est à vous se trouve dans `wp-content` et `wp-config.php` ; le reste appartient à WordPress et se remplace en bloc. Supprimez d'abord les anciens répertoires du cœur pour que les fichiers supprimés dans la nouvelle version ne traînent pas :

```bash
cd /var/www/blog
sudo rm -rf wp-admin wp-includes
sudo cp -a /tmp/wordpress/wp-admin /tmp/wordpress/wp-includes .
sudo cp -a /tmp/wordpress/*.php .
sudo rm -f wp-config-sample.php
```

Le `cp -a` de `*.php` écrase les fichiers de la racine (`index.php`, `wp-login.php`, `wp-settings.php` et le reste) mais pas `wp-config.php`, car la nouvelle archive n'en contient pas. Ne copiez pas `/tmp/wordpress/wp-content` : cela écraserait le thème et les greffons par défaut, ce qui est sans gravité, mais c'est aussi le seul répertoire avec lequel vous avez des raisons d'être prudent.

**Rétablissez les propriétaires, puis lancez l'étape de la base de données.** Les nouveaux fichiers appartiennent à celui qui les a décompressés ; rendez-les à root et lisibles :

```bash
sudo chown -R root:root /var/www/blog
sudo chown -R www-data:www-data /var/www/blog/wp-content/uploads
sudo find /var/www/blog -type d -exec chmod 755 {} \;
sudo find /var/www/blog -type f -exec chmod 644 {} \;
sudo rm /var/www/blog/.maintenance
```

Ouvrez maintenant `/wp-admin/upgrade.php` dans un navigateur. Si la version a modifié le schéma de la base, cette page applique le changement ; sinon, elle le dit. Dans les deux cas, la mise à jour est terminée.

## Greffons et thèmes, de la même façon

Le même raisonnement vaut pour `wp-content/plugins` et `wp-content/themes`, et la même méthode fonctionne : téléchargez l'archive depuis la page du greffon, vérifiez ce que vous pouvez, décompressez-la sur l'ancien répertoire en tant que root et rétablissez les propriétaires. J'ai décrit la danse des permissions pour cela dans [le deuxième billet sur la sécurité](@/blog/2010-07-09-wordpress-unix-security-2.md). C'est plus lent que le bouton. C'est aussi la seule façon de mettre à jour un greffon sans d'abord accorder au serveur web le droit d'installer n'importe quel code.

## En faire un script

Tout ce qui précède est déterministe, donc cela mérite un script qui prend l'archive en argument, et vous en aurez un dès la deuxième fois. Les deux parties à garder hors du script sont celles qui demandent un humain : lire les notes de version pour voir si quelque chose dont vous dépendez a changé, et vérifier le site ensuite. Chacune prend une minute. Le modèle de permissions que vous conservez en échange fait la différence entre un greffon compromis qui est un incident et un greffon compromis qui est une prise de contrôle.

## Quand le faire

Immédiatement pour une version de sécurité, que WordPress signale comme telle ; dans la semaine pour le reste. Un blog en retard d'un an est un blog dont les failles connues sont documentées publiquement, avec des exploits fonctionnels en pièce jointe. Mettre à jour à la main ne rend pas la correction plus lente. Ce que cela retire, c'est l'invitation permanente à faire effectuer la correction à votre place par quelqu'un d'autre.

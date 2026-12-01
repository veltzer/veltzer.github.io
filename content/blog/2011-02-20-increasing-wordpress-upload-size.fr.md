+++
date = 2011-02-20
description = "Les échecs d'envoi sous WordPress viennent de quatre limites PHP qui se surchargent les unes les autres, plus un plafond propre au mode multisite. Regardez d'abord phpinfo, puis corrigez celle qui s'applique."
slug = "increasing-wordpress-upload-size"
title = "Relever la limite d'envoi de WordPress, c'est trouver laquelle des quatre limites vous bloque"

[taxonomies]
tags = ["wordpress", "php", "administration-système"]
+++

« The uploaded file exceeds the upload_max_filesize directive in php.ini. » Tout administrateur WordPress rencontre ce message la première fois que quelqu'un tente d'envoyer une vidéo. Le remède tient en un réglage d'une ligne. Le problème, c'est que ce réglage peut se trouver à quatre endroits, qu'ils se surchargent les uns les autres, et que WordPress ajoute sa propre cinquième limite sur les installations multisites. Voici comment trouver laquelle vous arrête et comment la changer.

## D'abord, voir ce que vous avez

Ne devinez pas. Placez à la racine web un fichier `info.php` d'une seule ligne :

```php
<?php phpinfo();
```

Ouvrez-le dans un navigateur et cherchez `upload_max_filesize` dans la page. Le tableau montre deux colonnes, la valeur locale et la valeur maître. La valeur maître est celle du `php.ini` du système ; la valeur locale est celle qui s'applique à ce répertoire après toutes les surcharges. Notez aussi `post_max_size`, `memory_limit` et `max_execution_time`, car un envoi doit passer à travers toutes ces limites :

- `upload_max_filesize` est la taille d'un seul fichier envoyé.
- `post_max_size` est la taille de la requête entière ; elle doit donc être au moins égale à celle du fichier, et un peu plus.
- `memory_limit` doit être supérieure à `post_max_size`, sans quoi PHP manque de mémoire en traitant la requête.
- `max_execution_time` et `max_input_time` décident si un envoi lent est coupé avant d'être terminé.

Supprimez `info.php` quand vous avez fini. Il révèle au monde entier votre configuration PHP exacte, et il n'y a aucune raison de la publier.

## Première option : le php.ini du système

Si le serveur est à vous, le vrai remède est le fichier du système. Sous Debian et Ubuntu avec Apache, c'est `/etc/php5/apache2/php.ini` ; la page `phpinfo` donne le chemin exact sous « Loaded Configuration File ». Modifiez ces lignes :

```ini
upload_max_filesize = 64M
post_max_size = 72M
memory_limit = 128M
max_execution_time = 300
max_input_time = 300
```

puis redémarrez le serveur web :

```bash
sudo /etc/init.d/apache2 restart
```

Cela s'applique à tous les sites de la machine, ce qui est exactement ce que vous voulez, ou exactement ce que vous ne voulez pas.

## Deuxième option : un php.ini local

Sur un hébergement mutualisé, vous ne pouvez pas toucher au fichier du système, mais beaucoup d'hébergeurs font tourner PHP en CGI ou en FastCGI, et PHP lit alors un `php.ini` dans le répertoire du script exécuté. Placez à la racine de WordPress un fichier ne contenant que les lignes modifiées :

```ini
upload_max_filesize = 64M
post_max_size = 72M
memory_limit = 128M
```

Deux pièges. D'abord, le fichier s'applique au répertoire où il se trouve, pas aux sous-répertoires ; l'envoi est en réalité traité par `wp-admin/async-upload.php`, et il vous faudra peut-être une copie dans `wp-admin/` aussi. Ensuite, chez certains hébergeurs, le fichier doit s'appeler `php5.ini` ou `.user.ini`. La page `phpinfo` vous dit si votre changement a pris : si la valeur locale n'a pas bougé, PHP ne lit pas votre fichier.

## Troisième option : .htaccess

Si PHP tourne comme module Apache plutôt qu'en CGI, un `php.ini` local est ignoré, et l'équivalent est constitué de directives Apache dans `.htaccess` :

```apache
php_value upload_max_filesize 64M
php_value post_max_size 72M
php_value memory_limit 128M
php_value max_execution_time 300
php_value max_input_time 300
```

Si PHP *ne* tourne *pas* comme module, ces lignes provoquent une erreur 500 sur tout le site, car Apache ne connaît pas la directive `php_value`. C'est la façon rapide de savoir dans quel mode vous êtes : essayez, et si le site meurt, retirez les lignes et utilisez la deuxième option. Sur un hébergeur donné, une seule des options deux et trois fonctionnera, jamais les deux.

## Quatrième option : WordPress multisite

Vous avez relevé toutes les limites PHP, `phpinfo` le confirme, et les envois échouent encore à une taille inférieure. Alors vous êtes en multisite, et le réseau a son propre plafond. Il se trouve dans l'administration du réseau, sous Réglages, sous le nom « Max upload file size », en kilo-octets, avec une valeur par défaut de 1500. Cette page liste aussi les types de fichiers autorisés, ce qui explique qu'un `.mkv` puisse être refusé alors que sa taille convient. Relevez les deux à cet endroit. La même page comporte en outre un quota d'espace par site, qui compte le total des envois et non un fichier isolé, et qui bloque les envois avec un message différent et moins utile lorsqu'un site est plein.

## L'ordre à suivre

Regardez d'abord `phpinfo`, pour savoir si la limite est celle de PHP ou celle de WordPress. Si c'est celle de PHP, utilisez le fichier du système quand vous le pouvez, un `php.ini` local quand PHP est en CGI, et `.htaccess` quand c'est un module. Si les limites PHP sont déjà assez grandes, la réponse est sur la page des réglages du réseau. En procédant dans cet ordre, il faut dix minutes ; en procédant au hasard, on perd un après-midi sur un changement d'une ligne.

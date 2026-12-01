+++
date = 2010-07-09
description = "Un blogue WordPress fonctionne très bien sans aucune permission d'écriture pour le serveur web. Gardez les fichiers sous root, ouvrez-les seulement pour un téléversement et écartez les extensions qui exigent davantage."
slug = "wordpress-unix-security-2"
title = "WordPress et la sécurité UNIX (deuxième partie)"

[taxonomies]
tags = ["wordpress", "sécurité", "linux"]
+++

Pour sécuriser mon blogue, j'ai de nouveau livré bataille au puissant WordPress. Il s'avère qu'on peut faire tourner un blogue parfaitement sain sans que le serveur HTTP (généralement `www-data`) ait la moindre permission d'écriture sur le répertoire de son service.

Que suggérè-je ? Donnez la propriété de la zone de votre blogue à root. Quand vous savez que vous devez téléverser quelque chose dans WordPress, ouvrez les permissions des dossiers concernés. Cela arrive quand vous ajoutez ou retirez des extensions, téléversez des médias, des thèmes, etc. Une fois l'opération faite, refermez la sécurité. Certaines extensions (comme xLanguage) écrivent toutes sortes de fichiers journaux inutiles dans le dossier de téléversement au cours de leur fonctionnement. Évidemment, on ne peut pas les utiliser si l'on veut une meilleure sécurité.

Avantages : une meilleure sécurité.
Inconvénients : un peu d'inconfort et la nécessité d'écrire un petit script très simple qui fait le chmod à votre place. Et l'impossibilité d'utiliser certaines extensions stupides.

+++
date = 2010-06-25
description = "Firefox continue d'afficher une ancienne favicon longtemps après que Chrome l'a mise à jour. Supprimez-la du cache à la main, ou ouvrez simplement l'URL de la favicon pour la rafraîchir."
slug = "firefox-favicon-cache"
title = "Le cache des favicons de Firefox est trop zélé"

[taxonomies]
tags = ["navigateur"]
+++

J'ai récemment essayé de définir l'icône de certains sites, celle qu'on voit en petit sur l'onglet de la page consultée. Cette icône s'appelle `favicon.ico` et se trouve à la racine de votre serveur, qui réside dans `/var/www` sur les systèmes standards. En changeant cette icône et en rechargeant la page dans Chrome, l'icône a été mise à jour immédiatement. Pas de chance avec Firefox. Le seul moyen que j'aie trouvé est d'aller dans le cache de Firefox, situé dans `~/.mozilla/firefox/[some instance of firefox]/Cache`, et de supprimer l'icône. Le problème est que le dossier du cache contient des fichiers dont les noms sont des clés de hachage du cache, ce qui oblige à retrouver le bon fichier. Quelque chose comme `file * | grep icon` peut généralement aider. Si vous connaissez la taille exacte de l'icône recherchée, cela peut aider aussi, et si vous avez le fichier d'icône que vous voulez effacer du cache, vous pouvez lancer explicitement une recherche avec `cmp(1)`.

Addendum : un moyen bien plus simple consiste à pointer votre navigateur vers l'URL de la favicon, ce qui devrait mettre à jour son cache pour cette seule URL. Dans Firefox, cela a fonctionné même sans redémarrer le navigateur.
En plus de tout ce qui précède, dans Firefox la barre d'outils des signets peut afficher une favicon différente de celle de l'onglet. Pour cela, vous pouvez installer l'extension « Bookmark Favicon Changer » et
définir vous-même l'icône.

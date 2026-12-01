+++
date = 2011-05-13
description = "Quand des bibliothèques installées depuis les sources rendent incertain celle qu'un programme charge réellement, ldconfig -p affiche le cache de l'éditeur de liens dynamique et tranche."
slug = "debugging-shared-library-problems"
title = "Déboguer les problèmes de bibliothèques partagées"

[taxonomies]
tags = ["linux", "débogage"]
+++

Un conseil : il arrive que vous installiez des choses depuis les sources et que l'ordre de recherche des bibliothèques rende confus le fait de savoir laquelle vous utilisez réellement. Un outil utile est `ldconfig -p`, qui affichera pour vous le cache de l'éditeur de liens dynamique et vous permettra de comprendre quelles bibliothèques sont réellement utilisées.

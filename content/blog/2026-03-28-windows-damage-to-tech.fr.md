+++
date = 2026-03-28
description = "La production tourne sous Linux, et pourtant l'industrie a formé une génération de développeurs sous Windows, et elle en paie encore le prix en outillage, en culture et en années perdues."
slug = "windows-damage-to-tech"
title = "Les dégâts durables que Windows a causés à l'industrie technologique"

[taxonomies]
tags = ["windows", "linux", "opinion"]
+++

## La production tourne sous Linux. Le développement aurait dû aussi

Voici un fait qui devrait mettre mal à l'aise tout dirigeant du secteur : pratiquement toute l'infrastructure de production d'aujourd'hui tourne sous Linux. Serveurs cloud, conteneurs, clusters Kubernetes, chaînes CI/CD, systèmes embarqués, équipements réseau, supercalculateurs : du Linux, jusqu'au bout. Pourtant, pendant des décennies, l'industrie a formé ses développeurs sous Windows.

Ce décalage nous a coûté énormément.

## Une génération formée sur le mauvais système

Pendant environ 25 ans (du milieu des années 1990 au milieu des années 2010), l'environnement de développement par défaut de la plupart des entreprises et des universités était Windows. Les développeurs écrivaient leur code sous Windows, le testaient sous Windows, puis le déployaient sur des serveurs Linux où les choses se comportaient autrement. Cela a créé toute une classe de bogues et d'inefficacités qui ne devraient tout simplement pas exister :

* **Séparateurs de chemin et sensibilité à la casse** : Windows utilise des antislashs et des noms de fichiers insensibles à la casse. Linux utilise des barres obliques et distingue majuscules et minuscules. Combien de bogues de production ce seul décalage a-t-il causés ? Trop pour les compter.

* **Fins de ligne** : CR+LF contre LF. Des décennies d'outils, de configurations git et de contournements pour un problème qui n'existe que parce que les développeurs utilisent un autre système que la production.

* **Analphabétisme du script shell** : les développeurs Windows ont grandi avec CMD puis PowerShell, dont aucun ne se transpose au shell Bash/POSIX qui exécute chaque script de production, chaque Dockerfile et chaque chaîne CI. Cela a créé un déficit de compétences qui persiste aujourd'hui.

* **Modèles de permissions** : les ACL de Windows et les permissions POSIX de Linux sont fondamentalement différentes. Les développeurs qui n'ont jamais utilisé Linux ne comprennent souvent pas les permissions de fichiers, la propriété, ni le principe du moindre privilège tel qu'il est mis en oeuvre dans les systèmes de production.

* **Gestion des processus** : signaux, démons, systemd, cgroups, espaces de noms, les briques de la conteneurisation moderne, sont tous des concepts Linux que les développeurs Windows ont dû apprendre de zéro quand l'industrie est passée à Docker et à Kubernetes.

## Les dégâts culturels

Au-delà des compétences techniques, la domination de Windows a créé un problème culturel. Elle a enseigné aux développeurs que :

* **Les interfaces graphiques sont premières, la ligne de commande secondaire.** En production, c'est l'inverse. On se connecte aux serveurs en SSH. On écrit des scripts d'automatisation. On lit les journaux avec grep, awk et sed. La mentalité « interface graphique d'abord » a rendu les développeurs moins efficaces en exploitation.

* **Il n'est pas nécessaire de comprendre le système.** Windows cache activement ses entrailles. Linux expose tout sous forme de fichiers et de processus. La mentalité Windows du « ne vous souciez pas de ce qu'il y a dessous » produit des développeurs qui ne savent pas déboguer les incidents de production parce qu'ils n'ont jamais appris comment fonctionne réellement un système d'exploitation.

* **Les formats propriétaires sont normaux.** L'écosystème Windows a banalisé les formats fermés, les protocoles fermés et l'enfermement chez un fournisseur. Cela a ralenti l'adoption des standards ouverts et rendu l'interopérabilité plus difficile qu'elle n'aurait dû l'être.

## La taxe de l'outillage

L'industrie a dépensé des efforts énormes à construire des ponts entre le monde du développement sous Windows et celui de la production sous Linux :

* **Vagrant** puis **Docker Desktop pour Windows** : des projets entiers qui existent surtout pour permettre aux développeurs Windows d'exécuter des environnements Linux en local.

* **WSL (Windows Subsystem for Linux)** : Microsoft a fini par admettre elle-même le problème en embarquant Linux dans Windows. Songez-y : la solution pour développer sous Windows a été d'y faire tourner Linux.

* **Systèmes de build multiplateformes** : CMake, diverses abstractions de CI et d'innombrables Makefiles avec des branches propres à Windows. Une complexité qui n'existe que parce que les environnements de développement et de production ne correspondaient pas.

* **Cygwin et MSYS** : des efforts héroïques pour apporter les outils POSIX à Windows, utilisés par des millions de développeurs qui avaient besoin des outils Unix mais étaient coincés sur des machines Windows.

## Les années perdues

Les universités ont enseigné l'informatique sous Windows pendant des années. Les étudiants sortaient diplômés sans savoir se servir efficacement d'un terminal, écrire un script shell, ni comment fonctionne la gestion des paquets sous Linux. Leur premier emploi exigeait tout cela.

Les entreprises passaient ensuite des mois à intégrer ces développeurs dans des environnements de production Linux. Des ingénieurs seniors devenaient traducteurs à plein temps, expliquant des notions Linux qui auraient été évidentes si les développeurs avaient appris sur Linux dès le départ.

## Ce que nous devrions en retenir

La leçon n'est pas « Windows est mauvais » : il remplit son rôle pour les utilisateurs de bureau, les joueurs et certains flux de travail d'entreprise. La leçon est la suivante :

**Votre environnement de développement devrait correspondre à votre environnement de production.**

Ce principe, si évident rétrospectivement, a été ignoré pendant des décennies à cause de l'inertie du marché, d'accords de licence avec les universités et de l'idée que le système sur lequel on développe n'a pas d'importance. Il en a. Il en a toujours eu.

Aujourd'hui, l'industrie converge enfin. Les postes Linux sont viables pour les développeurs. macOS offre un environnement de type Unix. WSL existe pour ceux qui restent sous Windows. Les environnements de développement dans le cloud tournent nativement sous Linux. Les nouveaux développeurs ont plus de chances de rencontrer Linux tôt.

Mais n'oublions pas le coût. Des décennies de productivité réduite, des catégories entières de bogues qui n'auraient pas dû exister, une génération de développeurs qui a dû réapprendre des compétences fondamentales, et des milliards de dollars dépensés en outillage pour combler un fossé que nous avons nous-mêmes creusé.

L'industrie technologique a choisi le mauvais système par défaut pour ses développeurs, et nous en payons encore le prix.

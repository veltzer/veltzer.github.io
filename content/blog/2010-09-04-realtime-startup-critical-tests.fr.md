+++
date = 2010-09-04
description = "Vérifiez chaque condition d'environnement dont dépend une application temps réel, des versions du système à la mémoire libre et aux périphériques, dès sa première seconde, et arrêtez-vous si l'une échoue."
slug = "realtime-startup-critical-tests"
title = "Conseils de programmation temps réel : exécuter les tests critiques au démarrage de l'application"

[taxonomies]
tags = ["systèmes-embarqués", "programmation"]
+++

Le domaine de la programmation de systèmes embarqués a accumulé beaucoup de sagesse sur la manière d'écrire correctement une application temps réel. On en trouve des exemples dans la méthode qui consiste à diviser l'application en une phase de démarrage et une phase d'exécution, à éviter de quitter l'application, à éviter l'allocation et la libération dynamiques de mémoire à l'exécution, et ainsi de suite. La programmation en général a aussi accumulé beaucoup de sagesse, avec un principe très important : c'est à nous de contrôler notre logiciel, et non l'inverse, ainsi que l'idée de trouver les bugs et les problèmes le plus tôt possible, que ce soit à l'écriture du code, à l'assurance qualité, au déploiement ou au début de l'exécution.

La combinaison de ces deux éléments donne le principe du test des conditions critiques au démarrage de l'application. Selon ce principe, il faut transformer toutes les préoccupations d'environnement en tests exécutés pendant la phase de démarrage de votre application embarquée. Les conditions d'environnement à vérifier peuvent inclure, entre autres, les suivantes :

- Les versions du système d'exploitation ou de la bibliothèque C, car le logiciel peut être adapté à des versions précises de ceux-ci.

- La disponibilité et la version du patch temps réel, car le logiciel peut exiger des capacités temps réel.

- La précision de l'horloge temps réel du système, car le logiciel peut exiger une horloge système précise.

- L'utilisateur sous lequel le logiciel s'exécute, car le logiciel peut exiger, à un moment de son exécution, des permissions ou un utilisateur particuliers.

- L'espace disque libre, car le logiciel peut avoir besoin d'un certain espace disque.

- La mémoire libre, car le logiciel peut être lancé par erreur sur un système qui en a moins que nécessaire.

- Une instance déjà en cours d'exécution du même logiciel ou d'un autre, susceptible de gêner son fonctionnement.

- La disponibilité de certaines API du noyau ou de certains modules du noyau requis.

- La disponibilité de certains périphériques (fichiers de /dev) avec la permission d'y accéder.

Toutes ces vérifications devraient être exécutées dans la première seconde environ de l'exécution du logiciel et, contrairement à la sagesse habituelle, elles devraient provoquer l'arrêt du logiciel, sans passer à l'exécution normale. Cette tactique effrayante se justifie ainsi :

- Vous pouvez manquer les messages d'erreur de votre application et vous épuiser à chercher les erreurs aux mauvais endroits.

- Vous voulez que les erreurs apparaissent tôt, et tout ce qui peut être rendu visible tôt devrait l'être.

- J'ai vu trop de fois la confiance de programmeurs dans leur matériel, leur système ou leur environnement se rompre et mener à d'interminables heures d'effort perdu, que cette stratégie aurait permis d'éviter.

Certaines exigences sont de type *tout ou rien*, et il ne faut vraiment pas continuer sans elles.

- Certaines exigences des systèmes temps réel et embarqués sont si subtiles qu'on ne remarque même pas leur violation comme une erreur à l'exécution : on obtient simplement un comportement étrange du système. Elles sont très difficiles à localiser et doivent être évitées.

Ces vérifications devraient aussi être écrites de façon à pouvoir être facilement retirées quand le système s'est stabilisé, quand son environnement s'est stabilisé (par exemple au passage en production) ou pour réduire le temps de démarrage.

Ce principe est particulièrement important pour les programmeurs de systèmes temps réel et embarqués, pour plusieurs raisons :

- les systèmes temps réel et embarqués sont plus difficiles à déboguer et à surveiller.

- les systèmes temps réel et embarqués embarquent moins d'outils permettant de trouver les bugs.

- les applications temps réel et embarquées sont beaucoup plus sensibles que les autres aux changements d'environnement.

- les programmes embarqués interagissent généralement avec d'autres systèmes eux aussi en phase de débogage, ce qui peut lancer les développeurs dans d'interminables chasses aux bugs qui font perdre un temps précieux et leur font douter de toute leur conception, ou du système et des outils qu'ils utilisent.

- les systèmes logiciels embarqués tournent généralement 24 heures sur 24, 7 jours sur 7, et n'ont qu'une interface utilisateur finale, quand ils en ont une. De ce fait, beaucoup d'applications embarquées ne produisent qu'un long journal, ce qui pousse l'utilisateur à l'ignorer complètement ou transforme en tâche décourageante la recherche des lignes qui concernent des erreurs critiques.

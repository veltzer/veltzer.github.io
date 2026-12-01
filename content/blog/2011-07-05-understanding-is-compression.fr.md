+++
date = 2011-07-05
description = "Savoir, c'est comprimer : comprendre quelque chose, c'est pouvoir le dire plus court. Ce critère départage Ptolémée et Newton, et l'apprentissage automatique y parvient indépendamment."
slug = "understanding-is-compression"
title = "Comprendre, c'est comprimer"

[taxonomies]
tags = ["épistémologie", "science", "théorie"]
+++

Voici une définition qui me paraît exactement juste, et qui transforme une notion vague en une notion mesurable : **la connaissance est une compression de l'information. Comprendre quelque chose, c'est pouvoir le dire plus court.**

Ce n'est pas une métaphore. Cela donne un nombre.

## La suite

Étant donné 1, 4, 9, quelle est la suite ?

Vous dites 16. Mais −7 est également défendable : il existe un polynôme qui produit 1, 4, 9, −7, et c'est une fonction parfaitement légitime. Une infinité de fonctions passent par n'importe quel ensemble fini de points.

Pourquoi 16 est-il alors meilleur ? **Parce que sa formule est plus courte.** *n²* contre un polynôme de degré quatre aux coefficients malcommodes. Rien d'autre ne les distingue : pas les preuves, puisque les deux collent exactement aux données. Toute la préférence tient à la compression.

## Ptolémée, Newton, Einstein

Le même critère trie l'histoire de l'astronomie, et plus nettement que n'importe quel récit fondé sur les preuves.

Le système de Ptolémée fonctionnait. Il prédisait les positions des planètes avec une réelle exactitude, grâce à des épicycles, des cercles sur des cercles, réglés un par un. Mais il ne disait pas *pourquoi* Mars avait besoin de tel épicycle et Saturne d'un autre. Chacun était une stipulation séparée, ajustée à cette planète.

Newton expliquait tout ce que Ptolémée expliquait, avec des lois qui tiennent sur une fiche cartonnée, sans réglage planète par planète.

Imaginez une ligne qui va de la **description** des phénomènes à leur **compréhension**. Consigner les positions des planètes dans un tableau est de la pure description : longueur maximale, compression nulle. Les lois de Newton sont à l'autre bout : une couverture énorme à partir de presque rien. Ptolémée est au milieu. Il avait vu qu'il y avait des cycles, ce qui est une vraie compression, mais il payait les exceptions une à une.

**Le cas test.** En fait, Newton ne prédisait pas correctement toutes les orbites : la précession du périhélie de Mercure était fausse. Considérons donc « Newton Plus » : les lois de Newton avec une exception spéciale rapiécée pour Mercure.

Newton Plus explique *tout*. Est-ce une meilleure théorie ?

Non, et l'on peut maintenant dire précisément pourquoi. Elle couvre davantage mais comprime moins bien : pour l'écrire, il faut les lois plus l'exception. **Voilà ce que coûte le plaidoyer spécial, chiffré.** Einstein a ensuite battu Newton comme Newton avait battu Ptolémée : des lois plus simples, tout ce que Newton expliquait, plus Mercure, plus des prédictions que personne n'avait demandées.

## Pourquoi ce n'est pas simplement le rasoir d'Occam

Occam dit que l'explication la plus simple tend à être la bonne, toutes choses égales par ailleurs. C'est une heuristique, et notoirement vague : la plus simple en quel sens ? mesurée comment ?

La compression apporte la pièce manquante. On peut se demander **combien de données une théorie couvre et combien de bits il faut pour l'énoncer**, et comparer deux théories sur ce rapport. « Plus simple » cesse d'être un jugement esthétique pour devenir un jugement arithmétique.

Elle explique aussi *pourquoi* Occam fonctionne, ce qu'Occam ne fait pas. Une théorie qui comprime bien a trouvé une structure réelle dans les données, car c'est ce qu'est la compression. Une théorie qui comprime mal stocke les données au lieu de les expliquer.

## La corroboration par l'apprentissage automatique

Un autoencodeur prend une entrée, la fait passer par une couche étroite et la reconstruit. La couche étroite le force à écarter tout ce qui n'est pas nécessaire à la reconstruction, ce qui veut dire qu'il doit trouver de quoi les données sont réellement faites.

Le langage humain est énormément redondant : connecteurs, marques d'accord, syllabes sans information. Ce qu'un autoencodeur entraîné sur des phrases doit trouver, c'est le sens, car le sens est exactement ce qui survit à la compression maximale.

C'est pourquoi la traduction automatique fonctionne comme elle le fait : encoder la phrase en une représentation comprimée, puis la décoder dans l'autre langue. **La représentation comprimée est le sens.** Personne ne l'a conçue ainsi pour des raisons philosophiques ; c'est ce qui a marché.

Que deux lignes entièrement séparées, la philosophie de l'explication scientifique et l'ingénierie des réseaux de neurones, arrivent à la même identification me semble la meilleure preuve que cette identification est juste.

Comprendre, c'est comprimer.

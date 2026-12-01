+++
date = 2026-09-11
description = "Un mot exige des milliers de nombres parce que le sens vit dans les relations entre concepts, pas dans les lettres. La première leçon de linguistique est la première leçon de la recherche vectorielle."
slug = "embeddings-and-arbitrary-signs"
title = "Plongements de mots et arbitraire du signe"

[taxonomies]
tags = ["philosophie", "programmation", "épistémologie", "science"]
+++

Un ami qui construit sur une plateforme d'agents d'IA m'a posé une question que j'ai entendue depuis de plusieurs ingénieurs. La plateforme lui laissait le choix entre deux modèles de plongement d'OpenAI, l'un produisant des vecteurs de 3 072 nombres et l'autre de 1 536. Pourquoi, voulait-il savoir, un mot a-t-il besoin de milliers de nombres ? Le mot hébreu pour oiseau, ציפור, compte cinq lettres. Un espace à cinq dimensions ne suffirait-il pas ? Et s'il faut de la place pour les flexions, des oiseaux, mon oiseau et ainsi de suite, peut-être quelques-unes de plus ?

La question est bonne, car la bonne réponse est la première leçon de linguistique, et la plupart d'entre nous n'ont jamais eu cette leçon.

## Le sens n'est pas dans les lettres

L'intuition derrière la question est que la représentation d'un mot devrait d'une façon ou d'une autre découler du mot lui-même : son orthographe, sa longueur, sa racine et sa morphologie. Cette intuition est complètement fausse, et la raison en est vieille de plus d'un siècle.

Prenons le mot תפוח, pomme. Y a-t-il un lien entre ces lettres, ou les sons qu'elles notent, et le fruit croquant, rouge ou vert ? Aucun. Celui qui a employé le mot le premier n'en a pas extrait les consonnes de la peau du fruit. Quand Eliezer Ben-Yehuda a forgé עגבנייה pour la tomate, il a choisi une racine et un schème, et ce choix était une invention. Le seul endroit de l'univers où la relation entre עגבנייה et le légume rouge existe, c'est dans la tête des locuteurs de l'hébreu qui partagent la convention. Si la convention était allée dans l'autre sens, avec des pommes appelées tomates et des tomates appelées pommes, pas une seule propriété de l'un ou l'autre fruit n'aurait été différente.

C'est ce que Ferdinand de Saussure appelait l'arbitraire du signe. Un mot est un signifiant, une étiquette arbitraire, rattaché par accord social à un signifié, un concept. L'étiquette ne porte aucune information sur le concept. Ce n'est pas un défaut du langage ; c'en est l'essence. L'onomatopée et une poignée de mots symboliques sur le plan sonore sont les exceptions qui rendent la règle visible.

Une fois qu'on voit cela, la question du comptage de lettres se dissout. Un plongement n'est pas une représentation du mot ציפור. C'est une représentation du concept que les hébréophones appellent ציפור et que les anglophones appellent bird. L'orthographe n'y entre jamais, et ne le pourrait pas, car elle ne contient rien qui puisse y entrer.

## Pourquoi tant de dimensions

La deuxième question est meilleure et survit à la première réponse. Une langue compte peut-être de 50 000 à 150 000 mots en usage actif, flexions comprises. Même un espace à 3 072 dimensions restreint à des zéros et des uns compte 2^3072 points distincts, un nombre qui écrase tous les mots de toutes les langues ayant jamais existé. Si l'on voulait seulement distinguer les mots, 17 bits suffiraient, et 120 dimensions seraient un luxe absurde. À quoi servent donc les 2 950 autres ?

La réponse est que distinguer les mots n'est pas le but. Si c'était le cas, un identifiant entier suffirait, et c'est exactement ce qu'est l'index d'un dictionnaire. Le but d'un plongement est de placer les concepts dans un espace où la distance signifie quelque chose : où oiseau se tient près d'aigle et loin de reine, où roi moins homme plus femme tombe près de reine. Le vecteur n'est pas un identifiant. C'est une position, choisie de sorte que la proximité géométrique corresponde à la proximité sémantique.

C'est cette exigence qui dévore les dimensions. Pensez à un grand appartement où arrivent des dizaines de valises de différents pays. Vous voulez que celles de France soient proches, mais aussi celles qui contiennent des vêtements, celles de la même famille, celles qui partent vers la même destination. Chaque critère est un axe indépendant le long duquel les choses doivent être proches ou éloignées, et si vous n'avez que le sol à votre disposition, les critères se disputent. Deux dimensions permettent d'honorer un ou deux d'entre eux. Satisfaire simultanément des milliers de relations de similarité indépendantes, sans que deux d'entre elles entrent en collision, demande des milliers de degrés de liberté. La haute dimensionnalité n'est pas là pour stocker les mots. Elle est là pour donner de la place aux relations entre les mots.

Personne ne place les mots à la main. Les positions sont apprises sur un très vaste corpus, en observant quels mots apparaissent en compagnie de quels autres, et en ajustant jusqu'à ce que les mots qui fréquentent les mêmes compagnies se retrouvent voisins.

## Les nombres ne signifient rien par eux-mêmes

Mon ami a ensuite ouvert un vecteur et l'a regardé : 1 536 nombres à virgule flottante, tous compris à peu près entre moins 0,1 et 0,1. Que signifie le quinzième ? Est-ce « a des ailes » ? Est-ce « est un animal » ?

Ce n'est ni l'un ni l'autre, et non parce que la réponse serait secrète. Aucune coordonnée isolée n'a un sens qu'un humain pourrait nommer. Le sens du vecteur réside entièrement dans sa relation à tous les autres vecteurs : l'angle qu'il forme avec chacun, la distance à chacun. Faites pivoter tout l'espace et chaque nombre change tandis que chaque sens reste exactement le même, car les angles et les distances sont conservés. Le sens, dans un plongement, est purement différentiel.

C'est encore du Saussure. Il affirmait que dans la langue il n'y a que des différences, sans termes positifs : un mot signifie ce qu'il signifie par les mots qu'il n'est pas, par sa place dans le réseau des contrastes. Les linguistes décrivaient, en prose et depuis leur fauteuil, une structure que les gens de l'apprentissage automatique ont redécouverte par descente de gradient quatre-vingts ans plus tard. C'est l'une des convergences les plus satisfaisantes que je connaisse entre une théorie des sciences humaines et un résultat d'ingénierie.

## Ce que cela apporte en pratique

Rien de tout cela n'est de la philosophie pour la philosophie. Les plongements sont une technologie à part entière, plus ancienne que les grands modèles de langage qui les emploient aujourd'hui comme couche d'entrée, et indépendante d'eux. On peut prendre un corpus, transformer chaque passage en vecteur, stocker les vecteurs dans une base qui gère la recherche de plus proches voisins, et lui demander les passages les plus proches de « royauté » ou de « Shakespeare ». Aucun modèle génératif n'intervient. C'est ce que fait la génération augmentée par récupération avec les documents d'une entreprise : les indexer sous forme de vecteurs, aller chercher les plus proches de la question, et les remettre au modèle pour qu'il réponde à partir des documents plutôt que de son imagination.

Cela explique aussi pourquoi les systèmes sérieux gardent la vieille recherche plein texte à côté de la nouvelle recherche vectorielle. Les deux échouent de façons opposées. La recherche lexicale sur des jetons trouve les références exactes, les identifiants et les fragments de code, et échoue sur la paraphrase et les synonymes. La recherche sémantique sur des vecteurs trouve la paraphrase et les synonymes, et est désespérée pour les identifiants exacts, précisément parce qu'elle n'a jamais regardé les lettres. Les systèmes de production font donc tourner les deux et fusionnent les résultats classés, typiquement par fusion de rangs réciproques. La décision d'ingénierie de les combiner découle directement de la remarque linguistique : un index connaît le signifiant et l'autre connaît le signifié, et il faut les deux.

## La leçon

Les ingénieurs qui n'ont jamais suivi de cours de linguistique abordent les plongements avec l'intuition que le sens vit dans la chaîne de caractères. Ce n'est pas le cas. Il vit dans le réseau des relations entre concepts, et la chaîne est une poignée arbitraire qu'une communauté a convenu d'attacher à un nœud de ce réseau. Une fois cela compris, chaque choix de conception d'un modèle de plongement, la taille des vecteurs, l'insignifiance de chaque coordonnée prise isolément, la nécessité d'un second index lexical, en découle naturellement. La première leçon de linguistique se révèle être la première leçon de la recherche vectorielle.

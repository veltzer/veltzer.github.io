+++
date = 2012-03-11
description = "Un test a des entrées et une sortie qui devient périmée quand elles changent : c'est un produit de build. Que le build possède les tests, et un build vert signifie que les tests concernés ont réussi."
slug = "tests-belong-in-build"
title = "Les tests sont des produits de build, et le système de build devrait les posséder"

[taxonomies]
tags = ["programmation", "opinion"]
+++

La plupart des projets traitent les tests comme une cérémonie à part. Il y a le build, qui produit les binaires, et puis il y a « lancer les tests », qui est une autre commande, lancée à un autre moment, généralement par un autre mécanisme : un lanceur de tests, un script d'intégration continue, une cible Makefile nommée `test` qui ne dépend de rien et ne reconstruit rien. Les deux sont joints par convention et par habitude, non par quoi que ce soit que les outils comprennent.

Je pense que c'est à l'envers, et la raison n'est pas esthétique. **Un test est un produit de build comme un autre : il a des entrées, il a une sortie, et la sortie est périmée exactement quand les entrées changent.** Dit ainsi, le système de build en est le propriétaire évident, et le lanceur de tests séparé n'est qu'une réimplémentation, mal faite, du suivi des dépendances.

## Ce qu'est réellement un test

Réduisez un test à ce qu'il fait. Il prend un ensemble d'entrées, le code testé, le code du test lui-même, d'éventuels jeux de données ou fichiers, et produit une sortie : réussite ou échec, plus un journal. C'est exactement la forme d'une étape de compilation. Le compilateur prend des sources et des en-têtes et produit un fichier objet ; le test prend des sources et des jeux de données et produit un verdict.

Le système de build sait déjà traiter cette forme. Il sait ce qui dépend de quoi. Il sait que si vous avez touché `parser.c`, alors `parser.o` doit être reconstruit, puis tout ce qui lie `parser.o`. Ce qu'on ne lui dit généralement pas, c'est que `test_parser.passed` doit aussi être reconstruit, et que rien d'autre ne dépend de `parser.c` de façon intéressante.

Dites-le-lui. Faites du résultat du test un fichier :

```makefile
test_parser.passed: test_parser parser.o fixtures/parser_cases.txt
	./test_parser && touch $@

check: test_parser.passed test_lexer.passed test_io.passed
```

Le système de build fait alors le reste gratuitement. Touchez un jeu de données et seuls les tests qui le lisent se relancent. Touchez un en-tête utilisé partout et tous les tests se relancent, comme il se doit. Ne touchez rien et `make check` se termine dans le temps qu'il faut pour faire un `stat` sur quelques fichiers.

## Pourquoi le lanceur séparé est le mauvais outil

L'alternative habituelle est un lanceur de tests qui découvre tous les tests et les lance tous, à chaque fois. Il a deux modes d'échec, qui tirent en sens opposés.

**Il lance trop.** Sur un grand projet, la suite complète prend des minutes ou des heures, alors les gens cessent de la lancer en local. Ils poussent et attendent que la machine d'intégration continue leur dise, vingt minutes plus tard, qu'ils ont cassé quelque chose qu'ils auraient pu attraper en deux secondes. Une suite trop lente pour être lancée est une suite qui n'est pas lancée, et un test qui n'est pas lancé est de la documentation.

**Puis il lance trop peu.** Pour combattre le premier problème, on se met à sélectionner : ne lancer que les tests de ce répertoire, que ceux étiquetés `fast`, que ceux que je crois pertinents. La sélection est désormais faite par un humain qui devine les dépendances, ce qui est exactement le travail que le système de build existe pour faire mécaniquement. La devinette est fausse assez souvent pour que l'échec de vingt minutes en intégration continue revienne.

Un lanceur de tests ne peut pas résoudre cela, parce qu'il ne connaît pas le graphe de dépendances. Il sait quels fichiers sont des tests. Il ne sait pas quels tests se soucient du fichier que vous venez de modifier. Le système de build, lui, le sait, car cette connaissance est tout le contenu d'un système de build.

## Les objections

**Les tests ont des effets de bord.** Certains en ont : ils écrivent dans une base de données, ils occupent un port, ils ont besoin d'un service actif. Ce sont des tests d'intégration, et il faut les modéliser pour ce qu'ils sont, un produit qui dépend de l'environnement. Encodez l'environnement comme une entrée si vous le pouvez, et sinon, faites au moins échouer le build bruyamment plutôt que de faire semblant. La plupart des tests n'ont pas ce problème, et ceux qui l'ont ne justifient pas de maltraiter les quatre-vingt-dix autres pour cent.

**Les tests instables seront mis en cache comme réussis.** Un test qui réussit une fois puis échoue plus tard sans changement d'entrée n'est pas un test, c'est un générateur de nombres aléatoires, et mettre sa sortie en cache le révèle au lieu de le causer. Le remède est de corriger l'instabilité, et le système de build aide là aussi : quand une réussite en cache devient un échec sans que rien en amont ait changé, vous avez trouvé une instabilité avec certitude au lieu d'un soupçon.

**Le build devient plus lent.** Seulement la première fois. Ensuite il devient plus rapide que n'importe quel lanceur, parce qu'il fait le minimum.

## Le point plus profond

Si cela compte au-delà de la commodité, c'est que cela change le sens du mot « construit ». Une arborescence où le build a réussi mais où les tests n'ont pas été lancés est dans un état inconnu, et nous avons tous appris à la tenir quand même pour bonne parce que les tests étaient le problème de quelqu'un d'autre. Intégrez les tests au build et **un build réussi signifie que les tests que votre changement pouvait affecter ont réussi.** Rien de plus, rien de moins, et c'est mécaniquement vrai plutôt qu'espéré vrai.

C'est la manière la plus saine de relier les tests à leurs dépendances, parce que c'est la seule qui les relie vraiment. Tout le reste, c'est une personne qui se souvient de le faire.

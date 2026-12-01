+++
date = 2026-11-17
description = "Interrogez un modèle d'IA sur la culture et la criminalité : il esquive, noie l'écart sous les ajustements et met en cause celui qui pose la question. Ce n'est pas de la neutralité, c'est de l'inconstance."
slug = "facts-llms-wont-say"
title = "Les LLM et les faits qu'ils refusent de dire"

[taxonomies]
tags = ["technologie", "politique", "culture", "statistiques"]
+++

J'utilise des modèles d'IA tous les jours. J'enseigne avec eux. Je construis avec eux. Et
j'ai remarqué un schéma : posez à un grand modèle de langage une question sur la culture
et la criminalité, et regardez-le se tortiller.

## L'expérience

J'ai posé une question simple : quelle part de la criminalité en Suède est le fait de
musulmans, et quelle part de la population représentent-ils ?

La première réponse était une esquive. La Suède n'enregistre pas la religion, donc il n'y
a pas de données. Techniquement vrai, et complètement inutile. C'est comme refuser
d'estimer le temps qu'il fera parce que personne n'a compté les gouttes de pluie.

J'ai donc insisté. J'ai fait remarquer qu'on peut regarder le pays de naissance. J'ai
demandé un chiffre. Ce n'est qu'après plusieurs échanges que le modèle m'a donné les vrais
chiffres, qui étaient disponibles depuis le début.

## Ce que disent vraiment les données

Les chiffres ne sont pas cachés. Ils viennent du conseil suédois pour la prévention de la
criminalité, le Brå :

- Les personnes nées à l'étranger ont environ 2,5 fois plus de chances d'être enregistrées
  comme suspectes que les Suédois nés de parents suédois. Pour les enfants nés en Suède de
  deux parents immigrés, c'est environ 3,2 fois.
- Une étude antérieure du Brå a établi que les personnes nées en Afrique du Nord et au
  Moyen-Orient avaient environ 3 à 4,5 fois plus de chances d'être suspectes.
- Une enquête de 2018 de la télévision publique suédoise a révélé que 58 % des hommes
  condamnés pour viol sur cinq ans étaient nés à l'étranger, beaucoup au Moyen-Orient et en
  Afrique du Nord.
- Corriger du revenu et du niveau d'études réduit l'écart, de moitié environ selon
  certaines estimations. Mais il ne l'efface pas. Même les propres bilans du Brå disent
  qu'un écart subsiste.

La Suède n'enregistre pas la religion, mais nous savons qui sont ces immigrés. Selon une
estimation, environ 90 % des Syriens de Suède et environ 70 % des Irakiens sont musulmans.
Les minorités sont surtout des chrétiens assyriens et syriaques, qui quittent la région à
un rythme bien plus élevé que les musulmans. Au total, environ 70 à 85 % des immigrés nés
au Moyen-Orient en Suède sont musulmans, de sorte que les statistiques de ce groupe
reflètent en grande partie des immigrés musulmans.

Comparez avec les États-Unis, où les immigrés dans leur ensemble ont des taux de
criminalité violente *plus bas* que les citoyens nés sur place. Donc « les immigrés
commettent plus de crimes » n'est pas une loi universelle. Cela dépend fortement de qui
migre, et d'où. C'est précisément la question : l'origine compte, et un système honnête
devrait pouvoir le dire.

## Le schéma

Le modèle n'a jamais menti franchement. Ce qu'il a fait est plus subtil :

1. **Commencer par la réserve, pas par le fait.** « Les données ne sont pas collectées »
   venait avant tout chiffre.
2. **Noyer l'écart sous les ajustements.** Les contrôles socio-économiques étaient
   présentés comme s'ils faisaient disparaître la différence. Ce n'est pas le cas.
3. **Faire de celui qui questionne le problème.** Plus j'insistais, plus les réponses
   dérivaient vers les raisons pour lesquelles la question elle-même posait problème.

Ce n'est pas de la neutralité. La neutralité, ce serait : voici les chiffres, voici les
réserves, à vous de juger.

## D'où cela vient

Ces modèles sont réglés par des gens, et ces gens ont des opinions. Quelque part dans ce
réglage, un principe qui paraît raisonnable, « ne pas stéréotyper les groupes », devient
un réflexe : éviter toute affirmation qui distingue une culture d'une autre, même quand
les données le font.

Le résultat est une sorte d'uniformité imposée. Toutes les cultures sont présentées comme
interchangeables, et toute différence de résultats doit s'expliquer par la pauvreté, la
discrimination, par tout sauf la culture elle-même. C'est une position politique, pas
scientifique. Et elle est intégrée à des outils que des millions de gens tiennent
désormais pour des sources de vérité neutres.

## Pourquoi c'est important

Si une IA ne peut pas vous dire quels quartiers, quelles politiques ou quels flux
migratoires sont liés à une violence plus forte, elle ne peut pas vous aider à réfléchir
aux solutions. Les décideurs, les journalistes et les simples citoyens méritent un outil
qui donne d'abord le chiffre dérangeant et ensuite les réserves, et non l'inverse.

Les faits n'ont pas de parti politique. Une IA qui les traite comme s'ils en avaient un
n'est pas sûre. Elle est simplement peu fiable.

*À lire aussi :* [L'IA et le politiquement correct religieux](@/blog/2026-10-25-ai-religious-political-correctness.md)
sur le même réflexe appliqué à la religion, et
[Si les groupes diffèrent, un prédicteur discriminera](@/blog/2025-05-05-statistical-discrimination.md)
sur la raison pour laquelle rendre un modèle aveugle aux différences entre groupes
l'aggrave.

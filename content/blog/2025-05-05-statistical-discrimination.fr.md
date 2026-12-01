+++
date = 2025-05-05
description = "Si des groupes diffèrent par leurs taux de base, tout bon prédicteur les traite différemment, et l'aveugler le rend pire. C'est de l'arithmétique ; que faire ensuite est un choix politique."
slug = "statistical-discrimination"
title = "Si les groupes diffèrent, un prédicteur discriminera, et l'aveugler aggrave les choses"

[taxonomies]
tags = ["politique", "statistiques", "éthique"]
+++

Il y a quelques années, j'ai écrit un court article, en hébreu, sur la discrimination entre Noirs et Blancs américains par des logiciels. L'argument était impopulaire alors et je m'attends à ce qu'il le soit encore, alors laissez-moi l'énoncer le plus soigneusement possible, car la version soigneuse est la seule qui vaille d'être défendue.

**Si deux groupes diffèrent statistiquement par une caractéristique qui compte pour une décision, alors tout prédicteur un tant soit peu bon traitera différemment les membres des deux groupes, et un prédicteur auquel on l'interdit sera moins bon dans sa tâche.** Ce n'est pas une affirmation sur l'éthique des logiciels. C'est de l'arithmétique, et l'arithmétique se moque de ce que nous en pensons.

## Le cadre

Prenez n'importe quelle décision qui se prend par prédiction : qui obtient un prêt, qui obtient une libération sous caution, qui est signalé à l'aéroport, dont on lit le CV. Le décideur veut estimer quelque chose sur un individu, le remboursement, la récidive, la menace, la compétence, et ne dispose que d'une information partielle.

Supposons maintenant que deux groupes diffèrent par le taux de base de ce qu'on cherche à prédire. Peu importe pourquoi. Cela peut être l'histoire, la pauvreté, cent choses qui ne sont la faute de personne. La différence existe dans les données.

Un prédicteur qui connaît le groupe s'en servira, parce que c'est de l'information, et que l'information améliore la prédiction. C'est à cela que sert un prédicteur. Il produira donc des résultats différents pour les deux groupes, en moyenne, et quelqu'un appellera cela de la discrimination, et aura raison de le faire, au sens premier du mot.

## Le geste d'aveuglement

Le remède habituel consiste à retirer la variable de groupe. Ne pas dire au modèle la race, le sexe, le code postal.

Cela échoue deux fois.

Cela échoue d'abord parce que le groupe est encodé dans tout le reste. Le nom, l'adresse, l'école, le parcours professionnel, les magasins fréquentés : chacun porte une fraction du signal, et un modèle décent reconstitue le groupe à partir des fragments sans qu'on le lui ait jamais dit. Vous n'avez pas retiré l'information ; vous l'avez cachée à vous-même pendant que le modèle l'a toujours.

Cela échoue ensuite, et plus fondamentalement, même si l'aveuglement était parfait. Un prédicteur qui ne peut pas utiliser une différence réelle fait plus d'erreurs. Et ces erreurs ne se répartissent pas également. Quand on impose un seuil unique à deux populations aux taux de base différents, un groupe subit plus de faux positifs et l'autre plus de faux négatifs qu'avec un prédicteur qui saurait. **Le prédicteur aveugle n'est pas équitable. Il est injuste selon un autre schéma, et moins précis par-dessus le marché.**

On ne fait pas disparaître la différence dans les données en refusant de la regarder. On peut seulement choisir quelles erreurs on préfère commettre.

## La confusion qui rend la discussion difficile

L'essentiel de la chaleur de ce débat vient de ce qu'on mêle deux questions.

La première porte sur les groupes : diffèrent-ils, et un prédicteur qui le sait se comporte-t-il différemment sur eux ? Cette question a une réponse dans les données, et cette réponse est souvent oui.

La seconde porte sur les individus : que doit-il arriver à une personne donnée qui appartient à un groupe à la statistique défavorable ? Cette question n'est pas du tout tranchée par les données. Un taux de base renseigne sur une population. Il ne dit presque rien de la personne qui est devant vous, qui peut se trouver n'importe où dans la distribution.

J'ai écrit que [une étiquette n'est utile que parce qu'elle porte de l'information](@/blog/2023-08-24-labels-carry-information.md). L'envers, c'est que l'information qu'une étiquette porte est statistique, et que traiter un fait statistique comme un fait sur un individu est la véritable erreur. **Le prédicteur n'a pas tort de remarquer la différence. C'est le décideur qui a tort de cesser de remarquer là.**

## Où se trouve le vrai choix

La question honnête n'est donc pas de savoir s'il faut laisser la différence entrer dans le modèle. Elle y est déjà et n'en partira pas. La question honnête est de savoir ce qu'une société veut faire de prédictions sur des individus qui sont façonnées par des faits sur des groupes.

C'est une question politique et elle a plusieurs réponses défendables.

L'une consiste à accepter la prédiction et ses résultats inégaux, au motif que la précision sauve le plus de monde au total. Une libération sous caution décidée par le meilleur prédicteur disponible garde en détention plus de gens dangereux et en libère plus d'inoffensifs que toute alternative, et l'alternative est l'intuition d'un juge, qui est aussi un prédicteur, et un moins bon.

Une autre consiste à décider que certaines décisions ne doivent pas être prises par prédiction du tout, quel que soit le prix en précision, parce que le tort d'être jugé selon son groupe est un tort que nous refusons d'infliger dans ce domaine. C'est une position cohérente. Elle a un prix, et ce prix doit être énoncé : plus de mauvais prêts, plus de libérations erronées, plus de menaces manquées, ou l'erreur que produit le domaine concerné.

Une troisième consiste à utiliser la prédiction puis à corriger délibérément la répartition des erreurs, à l'étape de la décision plutôt qu'à l'intérieur du modèle, de sorte que l'arbitrage soit visible et soumis au vote plutôt que caché dans un seuil.

Ce qui n'est pas défendable, c'est la position qui domine la conversation publique : qu'il existe un prédicteur équitable, qu'il ne montrerait aucune différence entre les groupes, et que quiconque dont le modèle en montre une l'a mal construit. **Un tel prédicteur n'existe pas. L'exiger produit soit un mensonge sur le modèle, soit un modèle pire, et d'ordinaire les deux.**

## Pourquoi cela compte au-delà des logiciels

Les logiciels ont rendu le problème visible parce qu'un logiciel doit écrire la règle noir sur blanc. Un agent de prêt qui discriminait avait une impression ; un modèle de score a un coefficient, et le coefficient se lit. Le résultat est que nous débattons maintenant de quelque chose que les humains ont toujours fait, dans le premier cadre où on peut réellement le mesurer.

C'est une occasion. Pour la première fois nous pouvons voir l'arbitrage exactement : tant de précision pour tant d'inégalité des résultats, dans ce domaine, à ce seuil. Nous pourrions en décider ouvertement. Au lieu de cela, la conversation insiste pour que cet arbitrage soit un artefact de mauvaise ingénierie, et exige des ingénieurs qu'ils le fassent disparaître.

Ils ne le peuvent pas. Personne ne le peut. La différence est dans le monde, le prédicteur la rapporte, et la seule question qui reste est la nôtre : ce que nous faisons à la personne qui est devant nous, sachant ce que dit la statistique et sachant ce qu'elle ne peut pas dire. C'est une question à laquelle une société doit répondre, et ce serait bien plus facile si nous cessions de prétendre qu'il s'agit d'un bogue.

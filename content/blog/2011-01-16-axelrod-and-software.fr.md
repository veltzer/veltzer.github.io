+++
date = 2011-01-16
description = "Le tournoi d'Axelrod explique l'industrie du logiciel : l'enfermement propriétaire, c'est toujours trahir ; le logiciel libre, c'est donnant-donnant ; et la réciprocité, non l'altruisme, gagne le jeu répété."
slug = "axelrod-and-software"
title = "Le logiciel libre, c'est donnant-donnant ; l'enfermement propriétaire, c'est toujours trahir"

[taxonomies]
tags = ["logiciel-libre", "théorie-des-jeux", "programmation"]
+++

*The Evolution of Cooperation* de Robert Axelrod parle d'un tournoi. Des stratégies pour le dilemme du prisonnier itéré ont été soumises sous forme de programmes et jouées les unes contre les autres de très nombreuses fois. Le vainqueur, on le sait, fut la plus simple des candidates : donnant-donnant (tit for tat). Coopérer d'abord, puis faire ce que l'autre a fait la fois précédente. Elle a battu tous les schémas ingénieux soumis contre elle, y compris la stratégie qui trahit toujours.

Je trouve que c'est le meilleur cadre unique pour comprendre ce qui se passe dans l'industrie du logiciel depuis vingt ans, et je veux en exposer la correspondance.

## Le jeu

Deux parties qui échangent régulièrement des logiciels affrontent à chaque fois le dilemme du prisonnier. Chacune peut coopérer, c'est-à-dire utiliser des formats ouverts, documenter ses interfaces, partager ses améliorations, ou trahir, c'est-à-dire enfermer l'autre, cacher les interfaces, garder les améliorations. Dans un échange isolé, la trahison paie : vous gagnez l'enfermement et l'autre en supporte le coût.

Mais les échanges de logiciels ne sont pas isolés. Les mêmes éditeurs, utilisateurs et développeurs se retrouvent à chaque version, à chaque intégration, à chaque cycle d'embauche. Le jeu est donc itéré, et dans un jeu itéré le calcul change du tout au tout, ce qui est tout le résultat d'Axelrod.

## Toujours trahir

L'enfermement propriétaire est la stratégie que le tournoi d'Axelrod appelait ALL-D : trahir à chaque coup quoi que fasse l'autre. Des formats fermés pour que les fichiers ne puissent pas partir. Des protocoles non documentés pour que les concurrents ne puissent pas se connecter. Des conditions de licence qui punissent le client qui regarde ailleurs.

ALL-D réussit bien au début, contre des joueurs qui n'ont pas encore appris à qui ils ont affaire. Il extrait beaucoup de chaque échange. Puis il manque de partenaires, parce que tous ceux qui ont joué contre lui une fois se mettent à trahir en retour, et un tricheur entouré de tricheurs obtient le pire résultat que le jeu offre.

Ce n'est pas une métaphore. Toute organisation brûlée par un enfermement chez un éditeur se comporte différemment lors de l'achat suivant. La mémoire collective de l'industrie, ce sont les dernières manches du tournoi.

## Donnant-donnant

Le logiciel libre, c'est du donnant-donnant, presque par définition. Il coopère d'abord : le code est publié avant que quiconque ait rien fait pour le mériter. Il rend la pareille : contribuez et votre contribution est intégrée, tout le monde en profite, vous compris. Et il riposte à la trahison de la seule manière qui compte. La GPL dit que si vous prenez sans rien rendre, vous perdez le droit de prendre. Même les licences permissives ripostent socialement ; une entreprise qui pille un projet sans rien lui rendre découvre que ses développeurs refuseront de travailler avec elle.

**Donnant-donnant gagne le tournoi d'Axelrod pour quatre raisons, et le logiciel libre les réunit toutes.** Elle est gentille, c'est-à-dire qu'elle ne trahit jamais la première. Elle est vindicative, donc on ne peut pas l'exploiter longtemps. Elle est indulgente, et revient à la coopération dès que l'autre le fait. Et elle est lisible, si bien que quiconque joue contre elle comprend vite que coopérer est le seul moyen de gagner.

## Pourquoi la coopération gagne là où le jeu se répète

La condition d'Axelrod pour que la coopération soit stable est que l'ombre de l'avenir soit assez longue. Les joueurs doivent s'attendre à se revoir et accorder assez de valeur aux échanges futurs pour que trahir maintenant ne vaille pas de les perdre.

Le logiciel a une ombre de l'avenir extrêmement longue. Le code vit des décennies. Les formats survivent aux produits qui les ont créés. Les développeurs passent d'une entreprise à l'autre en emportant leurs habitudes et leurs rancunes. Un éditeur qui trahit aujourd'hui aura affaire dans dix ans aux mêmes clients, concurrents et ingénieurs, et ils s'en souviendront.

C'est pourquoi la stratégie ouverte gagne du terrain régulièrement plutôt que de s'imposer d'un coup. Elle ne bat pas l'enfermement dans une transaction isolée. Elle le bat sur la durée, à mesure que davantage de joueurs apprennent le jeu et passent à la réciprocité. Chaque serveur qui tourne sous Linux, chaque langage dont l'implémentation de référence est libre, chaque standard rédigé avant d'être implémenté est une manche du tournoi où donnant-donnant a marqué des points et ALL-D n'en a pas marqué.

## La moitié inconfortable

Ce cadre dit aussi quelque chose que les défenseurs du logiciel libre n'aiment pas entendre. Donnant-donnant n'est pas de l'altruisme. Il coopère parce que la coopération paie sur le long terme, et il riposte parce que la riposte est ce qui rend la coopération payante. Un projet qui ne riposte jamais, qui se laisse utiliser indéfiniment par des parties qui ne rendent rien, ne joue pas donnant-donnant. Il joue « toujours coopérer », et « toujours coopérer » perd contre tout le monde.

La morale d'Axelrod pour l'industrie n'est donc pas que partager, c'est bien. C'est que **la réciprocité est la stratégie qui gagne un jeu répété, et que le partage est ce à quoi ressemble la réciprocité quand le jeu est le logiciel.** Les éditeurs qui perdent n'ont pas compris que le jeu se répète. Les projets qui gagnent ne l'ont souvent pas compris non plus, mais leurs licences l'ont compris pour eux.

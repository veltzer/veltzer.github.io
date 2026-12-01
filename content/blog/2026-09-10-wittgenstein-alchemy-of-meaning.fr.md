+++
date = 2026-09-10
description = "Wittgenstein a vu que le sens est l'usage mais s'est arrêté à la description ; les plongements de mots l'ont mesuré. La philosophie du langage en est à l'alchimie face à la chimie."
slug = "wittgenstein-alchemy-of-meaning"
title = "Wittgenstein est aux plongements de mots ce que l'alchimie est à la chimie"

[taxonomies]
tags = ["philosophie", "programmation", "épistémologie", "science"]
+++

L'astrologie n'était pas stupide. Ceux qui la pratiquaient avaient remarqué que le ciel se meut selon des cycles, que ces cycles sont réguliers et que certains coïncident avec les saisons, les marées et les récoltes. Ce sont de vraies observations, et ce sont celles sur lesquelles l'astronomie s'est bâtie. L'alchimie n'était pas stupide non plus. Les alchimistes avaient remarqué que les substances se transforment, que certaines transformations sont réversibles et d'autres non, que la chaleur et le mélange comptent. La chimie a tout conservé. Ce que l'astronomie et la chimie ont fait, c'est prendre ces observations et leur donner des mathématiques et une méthode expérimentale ; cela fait, l'ancienne discipline n'avait plus rien à dire. Personne ne consulte un astrologue sur l'orbite de Mars.

La philosophie du langage se trouve aujourd'hui dans la même position face aux plongements de mots, et Wittgenstein en est l'alchimiste le plus intéressant.

## Ce que Wittgenstein a bien vu

Dans les *Recherches philosophiques*, Wittgenstein a démoli l'image classique selon laquelle un mot est une étiquette collée sur une idée fixe ou une essence platonicienne. À sa place, il a mis un slogan qui a bien vieilli : la signification d'un mot est son usage dans le langage. Les mots tirent leur sens de leur emploi dans les innombrables activités régies par des règles qu'il a appelées jeux de langage (ordonner, décrire, plaisanter, deviner), toutes enchâssées dans des formes de vie partagées. Et les catégories du langage naturel, remarquait-il, n'ont pas d'essence. Il n'existe aucune propriété commune à tout ce que nous appelons un jeu. Il existe à la place un réseau de ressemblances qui se recoupent, qu'il a nommé ressemblance de famille.

C'est une véritable observation, comparable à celle des planètes qui errent parmi les étoiles fixes. Le sens vient bien de l'usage. Les catégories sont graduées et floues. Quiconque bâtit une théorie du sens qui ignore ces faits en bâtira une fausse.

## Où il a jeté l'éponge

Puis Wittgenstein a fait ce que faisaient les alchimistes. Ayant fait l'observation, il l'a déclarée hors de portée d'un traitement systématique. Le langage étant une collection ouverte et mouvante de jeux, soutenait-il, toute tentative de construire une théorie explicative du sens est une erreur de catégorie. La philosophie « ne peut en fin de compte que décrire » l'usage du langage. « Il faut écarter toute explication, et la description seule doit prendre sa place. » La tâche de la philosophie était réduite à une thérapie : montrer à la mouche la sortie du piège à mouches en lui indiquant que son problème métaphysique était une confusion grammaticale.

Ce n'est pas une position modeste. C'est une forte affirmation empirique, à savoir que le phénomène du sens ne peut pas être modélisé, déguisée en humilité. Et elle a été formulée depuis un fauteuil, par un homme qui n'avait collecté aucune donnée, mené aucune expérience et rien formalisé. C'est exactement la position épistémique de l'astrologue qui prétend que l'influence de Saturne sur le tempérament est trop subtile pour l'arithmétique.

## Ceux qui ont fait l'arithmétique

Pendant que les philosophes débattaient de l'« usage » en séminaire, des linguistes d'un autre tempérament l'ont rendu mesurable. Zellig Harris et J. R. Firth ont énoncé l'hypothèse distributionnelle : on reconnaît un mot aux compagnies qu'il fréquente. Cette phrase ressemble au slogan de Wittgenstein, mais elle fait ce que Wittgenstein refusait de faire. Elle dit ce qu'est l'« usage ». L'usage est la distribution statistique des contextes dans lesquels un mot apparaît, et une distribution sur un corpus assez vaste est une chose qu'on peut compter.

Word2Vec, GloVe et leurs successeurs ont transformé le comptage en géométrie. Chaque mot est devenu un vecteur dense dans un espace de quelques centaines à quelques milliers de dimensions, et personne n'en a choisi les coordonnées. Elles ont été apprises en optimisant une tâche de prédiction sur des milliards de mots de texte réel. J'ai écrit à part sur [ce que sont ces vecteurs et pourquoi ils exigent tant de dimensions](@/blog/2026-09-11-embeddings-and-arbitrary-signs.md) ; ce qui compte ici, c'est ce qu'ils ont fait aux thèses philosophiques.

## Chaque mystère wittgensteinien est devenu un calcul

**La ressemblance de famille** devait être l'obstacle à la formalisation. Dans un espace vectoriel, c'est la situation par défaut. Un concept est une région, l'appartenance est une distance, et « jeu » se tient près de « sport », « compétition », « casse-tête » et « match », sans essence requise ni frontière nette nulle part. Ce que Wittgenstein disait impossible à saisir par une définition est saisi parfaitement par une métrique. Il avait raison de dire que les définitions ne fonctionnent pas. Il avait tort de croire qu'elles étaient la seule alternative.

**L'irrégularité** devait rendre le langage impropre aux mathématiques. Puis il s'est avéré que roi moins homme plus femme tombe à côté de reine, et que Paris moins France plus Japon tombe à côté de Tokyo. Le genre, le pluriel, le temps verbal, la relation « capitale de », le degré comparatif apparaissent tous comme des décalages à peu près linéaires que personne n'y a mis. Les philosophes ont passé des siècles à analyser l'analogie comme concept. C'est une soustraction de vecteurs.

**Les jeux de langage**, l'idée qu'un même mot signifie des choses différentes selon les activités, étaient le dernier refuge. Les plongements statiques n'avaient bien qu'un vecteur par mot, et les critiques le disaient. Les modèles contextuels ont levé l'objection : « avocat » dans « avocat plaidant » et « avocat » dans « salade d'avocat » reçoivent maintenant des vecteurs différents, calculés par attention sur les mots environnants. Le jeu local qui modifie le sens du mot n'est pas un mystère à décrire. C'est une fonction qu'on évalue.

## Pourquoi c'est de l'obsolescence et pas seulement du progrès

Ce serait généreux de dire que les plongements prolongent le programme de Wittgenstein. Ce n'est pas le cas. Son programme était qu'une telle chose ne pouvait pas exister. Mettons les deux côte à côte. Méthode : introspection sur ses propres intuitions linguistiques, contre apprentissage statistique sur des corpus avec une fonction de perte objective. Traitement de l'usage : une coutume sociale non quantifiable, contre une distribution de probabilité mesurable. Définitions : une barrière infranchissable, contre des grappes graduées. Pouvoir prédictif : nul, contre des performances sur l'analogie, la similarité et la classification. Production pratique : des paradoxes de séminaire dissous, contre la traduction automatique, la recherche et tous les agents conversationnels existants.

C'est le même tableau que l'on pourrait dresser pour l'astrologie et l'astronomie en 1700. Une colonne contient l'intuition et l'autre la science, et dès que la seconde existe, la première relève de l'histoire des idées.

Les confusions de Wittgenstein, celles que sa thérapie devait balayer, avaient une cause qu'il ne pouvait pas voir. Elles venaient de la tentative d'analyser un phénomène statistique de grande dimension avec une prose de petite dimension. Le piège à mouches, c'était le langage naturel lui-même, employé comme instrument d'analyse. L'algèbre linéaire a été la sortie, et on ne l'a pas trouvée en décrivant plus soigneusement.

## La leçon

J'ai déjà soutenu que [la philosophie, telle qu'on la pratique, échoue](@/blog/2012-09-16-why-philosophy-fails.md) parce qu'elle ne fixe jamais ses termes. La philosophie du langage en est le cas le plus fort, car ici la philosophie avait la bonne intuition et n'a rien produit, tandis que des ingénieurs avec la même intuition et une fonction de perte ont produit en dix ans une science du sens qui fonctionne. Le sens, c'est l'usage. Wittgenstein l'a dit ; Mikolov l'a mesuré. La différence entre ces deux verbes est la différence entre l'alchimie et la chimie, et dans l'étude du sens, la transition a déjà eu lieu. La philosophie spéculative du langage a fait son temps, supplantée par des outils qui marchent vraiment.

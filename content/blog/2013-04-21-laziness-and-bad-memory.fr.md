+++
date = 2013-04-21
description = "La paresse pousse à automatiser plutôt qu'à se répéter ; une mauvaise mémoire force à écrire un code assez clair pour n'avoir pas besoin d'être retenu. La diligence et la mémoire ne font que rendre le désordre supportable."
slug = "laziness-and-bad-memory"
title = "Les deux traits qui font un programmeur : la paresse et une mauvaise mémoire"

[taxonomies]
tags = ["programmation", "opinion"]
+++

Demandez ce qui fait un bon programmeur et l'on vous parlera d'intelligence, de curiosité, de sens du détail, de dispositions pour les mathématiques. Tout cela aide. Rien de cela n'est l'essentiel. J'ai vu beaucoup de gens apprendre à programmer, et les deux traits qui annonçaient qui deviendrait bon n'étaient sur la liste de vertus de personne. C'étaient la paresse et une mauvaise mémoire.

Je le dis au sens littéral, et je veux défendre les deux.

## La paresse

Le programmeur paresseux est celui qui, devant la perspective de faire deux fois la même chose, refuse. Non par principe. Par une répugnance réelle, physique, à retaper la même chose.

Cette répugnance est la racine de toutes les bonnes habitudes du métier. **L'automatisation, c'est la paresse avec un compilateur.** Celui qui écrit un script pour renommer deux cents fichiers n'est pas plus diligent que celui qui les renomme à la main ; il l'est moins, et il a trouvé le moyen de faire absorber par la machine la diligence qu'il refuse de fournir. Chaque fonction jamais extraite, chaque boucle jamais écrite, chaque système de build, chaque chaîne de déploiement, est un monument à quelqu'un qui ne voulait pas s'en donner la peine.

Le programmeur travailleur est un danger. Il copiera volontiers un bloc de code à cinq endroits en modifiant chacun légèrement, parce que c'est du travail, et que le travail est ce pour quoi il est là. Il exécutera à la main la procédure de livraison en quatorze étapes chaque vendredi pendant un an sans jamais penser que quatorze étapes qui ne varient pas sont un programme qui attend d'être écrit. Il ne ressent pas la répétition comme une douleur, et donc ne la corrige jamais. Sa diligence est exactement ce qui rend son code impossible à maintenir : lui peut le maintenir, au prix d'un grand effort, et il prend l'effort pour de la valeur.

Le programmeur paresseux ressent la répétition comme une douleur et la corrige tout de suite, parce que la corriger demande moins de travail que la troisième répétition. Voilà tout le mécanisme. Ce n'est pas une métaphore.

Il y a un second effet. La paresse vous fait lire la documentation. Le programmeur laborieux essaie dix-sept choses. Le paresseux pense : quelqu'un a sûrement déjà fait ça, où est-ce ? Et il trouve la fonction de bibliothèque, l'outil existant, l'idiome standard, parce que chercher coûtait moins d'effort que construire. La moitié de l'expertise consiste à savoir ce qui existe déjà, et la paresse est ce qui vous envoie chercher.

## Une mauvaise mémoire

Celui-ci ressemble à un défaut et c'est le plus important des deux.

Un programmeur doté d'une excellente mémoire peut garder dans sa tête un système vaste et brouillon. Il sait que l'indicateur de la ligne 340 interagit avec la globale de la ligne 1200, qu'il faut appeler `init` avant `configure` mais seulement à la deuxième exécution, que la variable nommée `count` contient en réalité une taille en octets. Il sait tout cela, et parce qu'il le sait, il ne le corrige jamais. Le désordre ne lui coûte rien. Il en est l'index.

Puis il part, ou il oublie, ou il hérite d'un second projet, et le système est impossible à maintenir, parce qu'il ne l'a jamais été que par sa mémoire.

Le programmeur à la mauvaise mémoire ne peut pas faire cela. Il ne peut pas retenir que `count` est en octets, alors il le renomme `size_bytes`. Il ne peut pas retenir l'ordre des appels, alors il fait appeler `init` par `configure`, ou le fait échouer bruyamment si l'étape a été sautée. Il ne peut pas retenir ce que fait une fonction, alors il lui donne un nom qui le dit, et si elle fait trois choses il la coupe en trois, parce que trois noms courts sont plus faciles à oublier et à retrouver qu'un long comportement. **Il écrit du code qui n'a pas besoin d'être retenu, parce qu'il est incapable de le retenir.**

C'est cela, la clarté. Chaque principe du bon code, des noms parlants, de petites fonctions, pas d'état caché, pas d'action à distance, est une technique pour rendre un système lisible à quelqu'un qui l'a oublié. Le programmeur à la mauvaise mémoire est ce quelqu'un chaque matin, et il écrit pour lui-même. Le résultat est un code que tous les autres peuvent lire aussi.

L'excellente mémoire a un coût de plus. Elle vous rend tolérant à la complexité, et la complexité est l'ennemie. Si vous pouvez garder en tête douze conditions qui interagissent, vous écrirez du code avec douze conditions qui interagissent, il sera correct, et personne d'autre ne pourra jamais y toucher. Celui qui n'en retient que quatre trouvera une conception qui n'en demande que quatre. La contrainte produit la simplicité.

## Les deux ensemble

Remarquez que les traits se renforcent mutuellement. La paresse vous fait refuser de vous répéter, donc vous abstrayez. Une mauvaise mémoire vous empêche de suivre l'abstraction si elle n'est pas claire, donc vous la nommez bien et la gardez petite. La paresse vous fait alors refuser de chercher à chaque fois comment la chose fonctionne, donc vous la faites fonctionner de la façon évidente. Et ainsi de suite, jusqu'à ce qu'il en sorte quelque chose de maintenable.

Les vertus conventionnelles n'ont pas cette propriété. L'intelligence permet de s'en tirer avec du désordre. La diligence permet de le soutenir. Une bonne mémoire permet de s'y orienter. Toutes trois rendent le désordre supportable, et un désordre supportable est un désordre qui survit.

## Ce qui en découle

Je ne dis pas qu'il faut essayer d'être paresseux ou distrait ; je ne suis pas sûr qu'on puisse le faire exprès. Je dis que si vous l'êtes, vous avez la matière première, et que lorsque vous recrutez, celui qui dit ne pas supporter de faire quoi que ce soit deux fois et ne pas se souvenir de ce qu'il a écrit le mois dernier vous dit quelque chose de bon sur lui-même.

Et je dis que si vous avez une mémoire brillante et une énergie sans limite, prenez garde. Écrivez comme si vous n'aviez ni l'une ni l'autre. Celui qui maintiendra votre code l'an prochain n'a ni l'une ni l'autre, et il y a de bonnes chances que ce soit vous.

+++
date = 2026-12-30
description = "Si chaque langue était une façon de penser à part, une seule machine n'en apprendrait pas cent aussi facilement. Les modèles de langage, une fois ouverts, montrent des pensées communes et bien des façons de les dire."
slug = "sapir-whorf-ai"
title = "Sapir-Whorf mis K.-O. par l'IA : un modèle, cent langues, les mêmes pensées"

[taxonomies]
tags = ["science", "technologie", "philosophie"]
+++

*Un modèle, cent langues, les mêmes pensées.*

Il y a une idée sur le langage que les gens instruits adorent répéter : chaque langue est une façon différente de penser. Apprenez une nouvelle langue, disent-ils, et vous gagnez un nouvel esprit. Perdez une langue, et l'humanité perd une façon de voir le monde.

Cette idée est connue sous le nom d'hypothèse de Sapir-Whorf, d'après les linguistes Edward Sapir et Benjamin Lee Whorf. Je n'y ai jamais cru. Pendant la plus grande partie de son existence, elle a été difficile à tester, parce qu'on ne peut pas démonter un esprit pour vérifier dans quelle langue il pense.

Puis nous avons construit des machines qui parlent.

## L'expérience que personne n'avait prévue

Personne n'a construit les grands modèles de langage pour tester Sapir-Whorf. Mais regardez ce qui s'est passé quand nous les avons construits.

Apprendre à une machine à bien parler une seule langue était l'un des problèmes les plus difficiles de l'informatique. Il a fallu des décennies. Lui apprendre à en parler cent n'a pas été cent fois plus difficile. Ce n'était même pas un nouveau problème. Les ingénieurs n'ont pas eu à inventer un esprit anglais, un esprit chinois et un esprit hébreu. Ils ont utilisé la même architecture et la même méthode d'entraînement, et ils ont ajouté du texte.

Si chaque langue portait sa propre façon de penser, cela n'aurait pas dû fonctionner aussi facilement. Cent langues seraient cent sortes de pensée, et un seul modèle devrait devenir cent penseurs différents. Au lieu de cela, nous avons obtenu un seul penseur avec cent façons de s'exprimer.

Et il les parle bien. Là où un modèle est faible, c'est le plus souvent dans les langues qui offrent peu de texte pour apprendre. La ligne de partage est la quantité de données, pas l'exotisme de la grammaire.

## Regarder à l'intérieur

Nous pouvons faire mieux que juger de l'extérieur, car un modèle, contrairement à un cerveau, peut être ouvert.

Des chercheurs d'Anthropic [ont demandé à leur modèle le contraire de « petit »](https://www.anthropic.com/research/tracing-thoughts-language-model) dans plusieurs langues et ont observé ce qui se passait à l'intérieur. Les mêmes concepts internes de petitesse et d'opposition s'allumaient à chaque fois et menaient au concept de grandeur. Ce n'est qu'ensuite qu'il sortait sous la forme d'un mot dans la langue de la question.

Une autre équipe [a entraîné des modèles sur différents mélanges de langues](https://arxiv.org/abs/2511.10840) et a trouvé la même structure : au milieu du réseau, les langues partagent un espace commun, et la langue particulière apparaît surtout vers la fin. C'était vrai même quand l'anglais était exclu de l'entraînement, ce n'est donc pas simplement de l'anglais déguisé.

La pensée est commune. La langue est la manière dont elle sort.

## La même carte

Ma preuve préférée est plus ancienne et plus simple.

Un ordinateur peut dresser une carte des mots d'une langue rien qu'en lisant du texte. Les mots qui s'emploient de façon semblable sont placés près les uns des autres : « chat » est près de « chien », et tous deux sont loin de « parlement ». Dressez une telle carte pour l'anglais. Dressez-en une autre pour une langue différente, séparément, à partir d'autres textes.

En 2017, des chercheurs ont montré que l'on peut [poser une carte sur l'autre](https://arxiv.org/abs/1710.04087) et obtenir un dictionnaire qui fonctionne, sans donner à l'ordinateur une seule phrase traduite. Cela a marché même pour des langues aussi éloignées que l'anglais et le chinois.

Pensez à ce que cela signifie. Si les locuteurs de langues différentes découpaient le monde de façons profondément différentes, leurs cartes auraient des formes différentes, et aucune rotation ne les ferait coïncider. Or elles coïncident. Pas parfaitement, mais assez bien pour traduire. Des peuples différents, de part et d'autre de la planète, avec des langues sans parenté, ont dessiné à peu près la même carte, parce qu'ils vivent dans le même monde et ont le même genre de cerveau.

## « Mais le modèle efface les différences en faisant la moyenne »

C'est la meilleure réponse que puisse donner un défenseur de Sapir-Whorf. Peut-être les différences sont-elles réelles, et le modèle les fond-il simplement en une moyenne fade.

Si c'était vrai, nous verrions les dégâts. Un modèle qui aurait effacé la façon de penser japonaise parlerait japonais comme un touriste. Ce serait grammatical et faux. Mais les modèles parlent couramment les grandes langues, avec leurs expressions, leurs manières et leurs plaisanteries. Si l'on peut retirer la prétendue façon de penser sans que rien ne manque, alors peut-être n'a-t-elle jamais été là.

## « Mais le modèle pense en anglais »

Il existe une objection plus tranchante. [Une étude](https://arxiv.org/abs/2502.15603) a regardé à l'intérieur de plusieurs modèles et a conclu que l'espace commun n'est pas neutre. Quand ces modèles écrivent en français ou en chinois, ils semblent souvent choisir d'abord les mots importants dans quelque chose de proche de l'anglais, et ne les traduire qu'ensuite. L'intensité du phénomène varie d'un modèle à l'autre, et celui qui le faisait le moins était celui que ses créateurs avaient entraîné le plus délibérément sur de nombreuses langues.

Supposons que ce soit exact. Cela ne sauve pas Sapir-Whorf. Cela aggrave son cas. Si une machine peut penser près de l'anglais et écrire tout de même un bon français et un bon chinois, alors le français et le chinois n'exigeaient pas une autre façon de penser. Un accent à l'intérieur n'est pas un autre esprit. Il indique seulement quelle langue la machine a le plus lue.

## Ce qu'il en reste

Pour être juste, Sapir-Whorf existe en deux versions.

La version forte dit que votre langue détermine ce que vous pouvez penser. Peu de chercheurs la défendent aujourd'hui. L'exemple le plus célèbre de Whorf était que les Hopis n'ont pas de concept du temps comparable au nôtre, et il s'est effondré quand un linguiste a étudié leur langue avec soin et l'a trouvée pleine de façons de parler du temps.

La version faible dit que la langue pousse un peu la pensée, et il existe quelques preuves en ce sens. Le russe a des mots de base distincts pour le bleu clair et le bleu foncé, et dans [une expérience bien connue](https://langcog.stanford.edu/papers/winawer2007.pdf) les locuteurs russes distinguaient un peu plus vite deux bleus quand les couleurs tombaient de part et d'autre de cette limite. Le gain était d'environ un dixième de seconde.

J'accorde volontiers le dixième de seconde. Mais regardez comme nous sommes tombés bas. On nous promettait des mondes différents, et nous avons obtenu une réaction un peu plus rapide à des nuances de bleu. Un anglophone voit les deux mêmes bleus. Il lui faut seulement deux mots de plus pour les décrire.

Il est vrai aussi qu'un modèle de langage n'est pas un être humain, et que ce qui se passe en lui ne prouve pas ce qui se passe en nous. Mais ces modèles ont appris de ce que nous avons écrit, nous, par milliards, dans toutes nos langues. S'il y avait cent façons de penser différentes dans ces textes, la machine qui les a tous lus aurait dû les trouver. Elle en a trouvé une.

## Pourquoi c'est important

Ce n'est pas seulement un débat pour linguistes. « Chaque langue est une façon unique de penser » est l'un des principaux arguments pour dire que le monde a besoin de milliers de langues, et que nous ne devrions même pas demander [ce qu'elles nous coûtent](@/blog/2026-12-29-uncounted-cost-many-languages.md).

Vous pouvez aimer votre langue. Vous pouvez vouloir la garder pour ses chansons, pour son histoire, ou parce que votre grand-mère la parlait. Ce sont de bonnes raisons. Mais ne me dites pas qu'une pensée serait perdue pour l'humanité sans elle. Tout ce qui peut se penser dans une langue peut se penser dans une autre. Nous avons désormais construit une machine qui le démontre, cent langues à la fois.

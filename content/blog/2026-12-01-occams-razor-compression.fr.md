+++
date = 2026-12-01
description = "Les théories plus simples gagnent parce qu'elles compressent mieux les données, non parce qu'elles sont plus jolies. Le rasoir d'Occam, c'est ce qu'on obtient quand on traite la connaissance comme une compression."
slug = "occams-razor-compression"
title = "Le rasoir d'Occam est un algorithme de compression"

[taxonomies]
tags = ["épistémologie", "science", "philosophie"]
+++

*Pourquoi l'explication la plus simple l'emporte, et ce que « simple » veut vraiment dire.*

Dans [Les gens ne sont pas des chiffres, et autres excuses](@/blog/2026-11-27-people-are-not-numbers.md), j'ai soutenu que la statistique est une compression, et que la connaissance en général est une compression : une carte, une loi de la physique, une moyenne prennent quelque chose d'immense et le rendent assez petit pour qu'on puisse penser avec. Je veux pousser cette idée un cran plus loin, vers la question de savoir comment la science choisit entre des théories.

La réponse habituelle est le rasoir d'Occam : quand deux explications collent aux faits, préférer la plus simple. Il porte le nom de Guillaume d'Ockham, un frère anglais du XIVe siècle, bien que la célèbre formule « les entités ne doivent pas être multipliées au-delà du nécessaire » ne se trouve pas dans ses écrits et lui ait été attachée plus tard. Quel qu'en soit l'auteur, presque tous les scientifiques l'utilisent, et presque personne ne sait dire pourquoi il devrait fonctionner.

## La mauvaise réponse : la simplicité est jolie

La justification courante est esthétique. Les théories simples sont élégantes. La nature aime l'élégance. Les physiciens parlent de belles équations comme si la beauté était une preuve.

Ce n'est pas un argument. Pourquoi l'univers se soucierait-il de ce que nous trouvons joli ? Beaucoup de choses vraies sont laides. L'orbite de Mercure dérive un peu plus que ne le prévoit la théorie de Newton. Le modèle standard de la physique des particules compte une vingtaine de paramètres libres, environ dix-neuf, que personne ne sait dériver de quoi que ce soit. La biologie est un tas d'accidents et de rustines. Si la simplicité n'était qu'une affaire de goût, le rasoir serait un préjugé, et il faudrait le jeter.

Ce n'est pas du goût. Il y a une raison précise pour laquelle les théories plus simples gagnent, et elle vient directement de la compression.

## Une théorie est un fichier compressé

Pensez aux données comme à un long fichier : toutes les mesures que quiconque a jamais faites des corps qui tombent, des planètes, des marées. Pensez maintenant à une théorie comme à un programme qui reproduit ce fichier.

Vous pourriez « expliquer » les données en les énumérant simplement. C'est aussi une théorie, au sens trivial : elle colle parfaitement à chaque observation. Elle est aussi inutile. Elle est aussi longue que les données elles-mêmes, ne compresse rien, et ne dit rien de la prochaine mesure.

La loi de la gravitation de Newton est un programme court. Quelques lignes de mathématiques et une poignée de conditions initiales régénèrent les positions des planètes, la trajectoire d'un boulet de canon et l'horaire des marées. Le programme est minuscule, les données sont énormes. Ce rapport, c'est ce que nous voulons dire quand nous disons qu'une théorie explique quelque chose.

La vraie comparaison entre deux théories n'est donc pas « laquelle est la plus jolie » mais « laquelle donne la description totale la plus courte » : la longueur de la théorie plus la longueur de tout ce que la théorie ne prédit pas, qu'il faut encore écrire sous forme de liste d'exceptions. Les théoriciens de l'information appellent cela le principe de longueur de description minimale, élaboré par Jorma Rissanen à la fin des années 1970, et il repose sur la complexité de Kolmogorov, la longueur du plus court programme qui produit une chaîne donnée. Ray Solomonoff a montré dans les années 1960 que si l'on pondère chaque explication possible par sa longueur, en donnant plus de poids aux programmes courts, on obtient une méthode de prédiction démontrablement aussi bonne que n'importe quelle méthode calculable à long terme.

C'est le rasoir d'Occam, énoncé en mathématiques. Non pas « préférez la jolie théorie », mais « préférez la théorie qui compresse le mieux les données ».

## Pourquoi la compression prédit

Voici la partie qui en fait plus qu'une simple comptabilité. Une théorie qui compresse bien prédit aussi bien, et ce n'est pas une coïncidence.

Si un programme court reproduit un long fichier, c'est que le fichier contient un motif, et que le programme l'a saisi. Les motifs se poursuivent. La prochaine position de la planète, la prochaine marée, suivront la même règle. Une théorie longue et rapiécée, qui exige une clause spéciale pour chaque observation, n'a rien saisi ; elle a appris par cœur. Et apprendre par cœur ne dit rien du cas suivant.

Tout programmeur et tout statisticien connaît cet échec sous son nom : le surapprentissage. Donnez à un modèle assez de paramètres et il collera parfaitement à n'importe quelles données, bruit compris. Tracez un polynôme de degré quatre-vingt-dix-neuf par cent points : il passera exactement par chacun, puis oscillera follement entre eux et prédira n'importe quoi. Le modèle à trois paramètres qui manque chaque point de peu prédira bien mieux le cent unième. Il a compressé. L'autre a copié.

## Les épicycles

L'histoire de l'astronomie en offre l'exemple le plus net.

Le système de Ptolémée plaçait la Terre au centre et faisait se mouvoir les planètes sur des cercles portés par des cercles, les épicycles, pour rendre compte de leur manière de sembler parfois reculer dans le ciel. Cela fonctionnait. Pendant des siècles, il a prédit les positions des planètes assez bien pour les calendriers et la navigation. Quand les observations s'amélioraient et que les prédictions dérivaient, les astronomes pouvaient toujours arranger les choses en ajustant les cercles ou en ajoutant des paramètres.

Copernic a placé le Soleil au centre. Son système d'origine, qui utilisait encore des cercles parfaits, n'était pas en réalité plus précis que celui de Ptolémée, et il avait encore besoin de ses propres épicycles. Ce qu'il avait, c'était une meilleure compression : le mouvement rétrograde des planètes cessait d'être un fait distinct à rapiécer pour chaque planète et devenait la conséquence d'un seul fait, que la Terre bouge aussi. Puis Kepler a remplacé les cercles par des ellipses, et tout l'appareil s'est effondré en trois lois brèves. Puis Newton a déduit les lois de Kepler d'une seule loi de gravitation.

Chaque étape était un programme plus court pour le même fichier. C'est pourquoi c'était un progrès.

Remarquez aussi ce que le système ptoléméen rapiécé pouvait faire : coller à n'importe quoi. Avec assez d'épicycles, on peut approcher n'importe quelle courbe fermée. Cette souplesse avait l'air d'une force. C'était le signe que la théorie avait cessé de rien dire.

## Ce que « plus simple » ne veut pas dire

Ce point de vue dissipe plusieurs confusions sur le rasoir.

**Plus simple ne veut pas dire moins de mots en français.** « Dieu l'a fait » est très court à dire. Comme programme, c'est énorme, parce qu'il ne génère pas les données ; pour reproduire les observations réelles, il faudrait ajouter chaque observation comme exception. Il ne compresse rien. C'est la liste des données avec une étiquette dessus.

**Plus simple ne veut pas dire que l'univers est simple.** Le rasoir ne fait aucune affirmation sur la nature. C'est une règle sur la description sur laquelle parier, étant donné ce qu'on a vu. Si le monde se révèle compliqué, la plus courte description adéquate sera compliquée aussi, et c'est très bien. La relativité générale est plus difficile à écrire que la loi de Newton, et elle gagne quand même, parce que la loi de Newton plus la liste de ses échecs (l'orbite de Mercure, la déviation de la lumière) est plus longue que les équations d'Einstein.

**Plus simple ne veut pas dire ignorer les données.** Une théorie courte qui échoue à prédire la moitié des observations n'est pas courte du tout une fois qu'on ajoute la moitié qu'elle a ratée. Le coût des exceptions fait partie de la facture.

## Le rasoir dans la vie quotidienne

La même logique vaut hors de la science. Votre voiture ne démarre pas par un matin froid. Une explication : la batterie est faible. Une autre : un voisin rancunier s'est faufilé la nuit et l'a sabotée sans laisser de trace. Les deux collent au fait. La première est un programme court qui explique aussi pourquoi c'est arrivé l'hiver dernier et pourquoi les phares paraissaient faibles. La seconde exige un voisin, un motif, une compétence, une occasion et une commode absence de preuves, chacun étant une hypothèse distincte sans rien d'autre pour l'étayer.

Les théories du complot échouent au rasoir pour exactement cette raison. Chaque nouveau fait gênant est absorbé en ajoutant un autre acteur caché ou une autre dissimulation. La théorie grossit avec les données au lieu de les compresser. C'est de nouveau le schéma des épicycles, et c'est le signe le plus clair qu'une théorie a cessé d'expliquer pour se mettre à apprendre par cœur.

## Conclusion

Le rasoir d'Occam n'est ni une préférence esthétique ni un article de foi sur un univers bien rangé. C'est ce qui découle du moment où l'on accepte que la connaissance est une compression. Une théorie vaut exactement ce qu'elle raccourcit la description de ce que nous observons, et une théorie qui la raccourcit a trouvé un motif qui tiendra dans le cas suivant.

Alors quand quelqu'un demande pourquoi la science préfère la théorie la plus simple, la réponse n'est pas que les théories simples sont belles. C'est qu'une théorie incapable de compresser les données ne les a pas comprises.

+++
date = 2026-12-01
description = "Le code hérité et les textes sacrés partagent le même sort : personne n'ose les réécrire, alors on les réinterprète sans fin et on les enfouit sous des contournements pour des problèmes que leurs auteurs n'ont jamais imaginés."
slug = "legacy-code-sacred-texts"
title = "Code hérité et textes sacrés"

[taxonomies]
tags = ["programmation", "religion", "histoire"]
+++

*Pourquoi personne ne réécrit le vieux code, et ce que cela coûte.*

Tout programmeur qui a travaillé dans une grande entreprise connaît ce module. Il a été écrit il y a quinze ans par quelqu'un qui est parti depuis. Personne ne le comprend entièrement. Il n'a aucun test. Tout en dépend. Et il existe une règle non écrite : on n'y touche pas. On l'appelle, on l'enveloppe, on le contourne, mais on ne le modifie pas.

J'ai passé une bonne partie de ma vie au contact de ce genre de code, et une autre bonne partie au contact de textes religieux. À un moment, j'ai remarqué que c'était la même chose. Non pas comme une métaphore, mais par la façon dont ils se comportent avec le temps. Ce sont deux textes qu'on ne peut pas réécrire, qui doivent continuer à fonctionner dans un monde que leurs auteurs n'ont jamais imaginé, et qui accumulent donc de l'interprétation et des contournements jusqu'à ce que les contournements dépassent l'original.

## La règle qu'on ne peut pas enfreindre

Le code hérité devient intouchable pour une raison simple : trop de choses en dépendent, et personne ne sait ce qui va casser. Le coût d'une modification est inconnu, alors on le tient pour infini.

Un texte sacré devient intouchable pour une raison plus forte : on croit qu'il vient de Dieu. On ne corrige pas un bogue dans un commandement divin. Si le texte dit quelque chose qui ne fonctionne plus, ce n'est pas le texte qui a tort. C'est votre lecture.

Dans les deux cas, le résultat est le même. Quand l'original ne correspond plus à la réalité, personne ne le modifie. On ajoute une couche par-dessus.

## Les contournements dans la loi

Le droit juif est l'exemple le plus clair que je connaisse, parce qu'il est si bien documenté.

Le Deutéronome 15 ordonne que toutes les dettes soient annulées tous les sept ans. C'est une règle généreuse dans une petite société agricole. Dans une économie marchande, c'est un désastre : plus personne ne prête à l'approche de la septième année, ce que le texte lui-même redoute. Hillel n'a pas abrogé le commandement. Il ne le pouvait pas. Il a institué le *prozbul*, un acte par lequel le prêteur remet ses créances au tribunal ; comme les dettes dues à un tribunal ne sont pas annulées, le prêt survit. Le commandement est toujours là. Simplement, il ne fait plus rien.

Cette même septième année interdit de travailler la terre d'Israël. Quand les agriculteurs juifs tentaient de survivre dans les colonies agricoles de la fin du XIXe siècle, une année sans culture aurait pu les anéantir. La réponse, approuvée entre autres par le rabbin Yitzhak Elchanan Spektor, fut le *heter mechira* : la terre est vendue à un non-Juif pour l'année, elle n'est donc techniquement pas une terre juive, et on peut la travailler. On l'utilise encore aujourd'hui en Israël, et on en discute toujours.

Il est interdit de porter des objets dans le domaine public le jour du Shabbat. On entoure donc une ville d'un *eruv*, un fil sur des poteaux qui transforme toute la ville, juridiquement, en un seul domaine privé. Il est interdit de posséder du pain levé pendant la Pâque. On le vend donc à un non-Juif avant la fête et on le rachète après, sans qu'il quitte jamais le placard.

Il y a aussi la réinterprétation, qui est un contournement dans la lecture plutôt que dans la pratique. « Œil pour œil » fut lu par les rabbins du Talmud comme une compensation financière. Le fils rebelle du Deutéronome 21, qui doit être lapidé, fut entouré de tant de conditions qu'un avis du Talmud affirme qu'un tel cas ne s'est jamais produit et ne se produira jamais. Le texte est préservé mot pour mot. Son sens est discrètement remplacé.

## Les contournements dans le code

Regardons maintenant ce que fait le logiciel.

Des programmes COBOL écrits dans les années 1960 et 1970 font encore tourner une grande partie des systèmes bancaires, d'assurance et administratifs du monde. En avril 2020, quand les demandes d'allocations chômage ont explosé au début de la pandémie, le gouverneur du New Jersey a publiquement demandé des volontaires connaissant le COBOL, parce que le système qui versait les allocations était écrit dans ce langage et qu'il restait peu de gens capables de le maintenir. Personne ne l'avait réécrit en un demi-siècle. Il était trop important pour qu'on y touche, donc on n'y avait jamais touché.

Microsoft Windows est célèbre pour faire tourner de vieux programmes. Joel Spolsky, qui a travaillé chez Microsoft, a raconté une histoire de l'équipe de Windows 95 : le SimCity original lisait la mémoire juste après l'avoir libérée. Cela fonctionnait par chance sous DOS. Sous Windows 95, il plantait. Microsoft n'a pas demandé que le jeu soit corrigé ; ils ont ajouté à Windows du code qui détecte SimCity et fait tourner l'allocateur de mémoire dans un mode spécial pour lui. Windows est plein de ces rustines : toute une couche de compatibilité dont l'unique rôle est de continuer à faire semblant que le monde est toujours celui pour lequel les vieux programmes ont été écrits.

Et tout programmeur a déjà vu la fonction dont un paramètre est ignoré, conservé uniquement pour que les anciens appelants compilent encore. Le drapeau dont le nom signifie le contraire de ce qu'il fait. Le commentaire `DO NOT REMOVE` sans aucune explication. Chacun est un petit *prozbul* : l'original reste, et l'on ajoute quelque chose qui annule ce qu'il dit.

## Pourquoi cela arrive

Le mécanisme est le même dans les deux cas.

Premièrement, les auteurs originels ne sont plus là. On ne peut pas demander à Moïse ce qu'il voulait dire, ni au prestataire qui a écrit le module de facturation en 2009. Il ne reste que le texte, et le texte ne peut pas s'expliquer lui-même.

Deuxièmement, le monde a changé. Les auteurs écrivaient pour les problèmes qu'ils connaissaient. L'annulation des dettes avait du sens dans un monde sans banques. Les années à deux chiffres avaient du sens quand la mémoire coûtait cher et que l'an 2000 était à des décennies. Ni les uns ni les autres n'étaient stupides. Ils écrivaient pour leur monde, et leur monde a pris fin.

Troisièmement, et c'est le plus important, il y a la conviction que l'original ne doit pas être changé. Pour le code, c'est la peur : personne ne sait ce qui va casser. Pour l'Écriture, c'est la foi : le texte est parfait par définition. La peur et la foi produisent le même comportement. Le texte est préservé, et l'effort qui aurait dû servir à le corriger sert à l'interpréter.

Et l'interprétation ne cesse de croître. La Mishna commente la Torah, le Talmud commente la Mishna, les commentateurs commentent le Talmud, les codes commentent les commentateurs, et les responsa commentent les codes. Les systèmes hérités grandissent de la même façon : une enveloppe autour du module, un adaptateur autour de l'enveloppe, un service devant l'adaptateur. Dans les deux cas, le nouvel arrivant doit apprendre toutes les couches pour comprendre quoi que ce soit, et l'expertise nécessaire pour s'y retrouver devient un métier à part entière.

## La différence

Il y a une différence importante, et c'est tout l'enjeu.

Les programmeurs savent que le code hérité est un problème. Nous l'appelons dette technique. Nous admettons que le module est intouchable parce que nous avons peur, et non parce qu'il est bon. Tout ingénieur rêve de la réécriture, et parfois, quand le coût des contournements finit par dépasser le coût du risque, la réécriture a vraiment lieu. L'ancien système est retiré. Les gens sont contents.

Les traditions religieuses ne peuvent pas l'admettre. Les contournements ne s'appellent pas une dette ; ils s'appellent la sagesse. Le *prozbul* n'est pas présenté comme la preuve que la loi originelle a échoué, mais comme la preuve du génie des sages. Qu'un texte ait besoin de siècles de rapiéçage pour rester vivable n'est pas pris pour le signe qu'il a été écrit par des gens pour leur propre époque, ce qui est l'explication évidente. On y voit le signe de sa profondeur infinie.

Un bon ingénieur qui regarde une base de code où chaque règle a une exception qui l'annule en tire la conclusion honnête : les règles ont été écrites pour un autre monde, et il faut les remplacer. La même conclusion vaut pour le texte. Une règle qu'il faut contourner pour mener une vie normale n'est pas une règle profonde. C'est une règle ancienne. C'est aussi, je crois, une grande part de la raison pour laquelle [les croyants mentent](@/blog/2026-11-27-why-the-faithful-lie.md) : quand le texte ne peut pas avoir tort, quelque chose d'autre doit céder.

Le code hérité a au moins une excuse. Le réécrire est risqué et coûteux. Admettre qu'un texte antique a été écrit par des gens antiques ne coûte rien d'autre que de l'orgueil.

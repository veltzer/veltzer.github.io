+++
date = 2011-05-22
description = "Comme une mutinerie en mer, un fork a besoin d'un grief sans canal pour s'exprimer. Un projet qui parle plus que ses mainteneurs ne le feraient naturellement reste entier."
slug = "forks-are-mutinies"
title = "Un fork est une mutinerie, et les mutineries naissent là où personne n'avait le droit de parler"

[taxonomies]
tags = ["logiciel-libre", "culture"]
+++

Tout projet open source a, quelque part dans son histoire, un fork. Quelqu'un a pris le code, lui a donné un nouveau nom et s'en est allé avec une partie de la communauté. Nous traitons ces événements comme le temps naturel du mouvement. Je voudrais suggérer qu'ils sont quelque chose de plus précis, et que cette précision est utile.

Un fork est une mutinerie. Et les mutineries ont une anatomie bien connue.

## Ce qu'exigeait une mutinerie en mer

Les navires de l'âge de la voile étaient parmi les institutions les plus hiérarchisées que les êtres humains aient jamais bâties, et c'étaient aussi des cocottes-minute flottantes : quelques centaines d'hommes, des mois en mer, aucune issue, et un capitaine à l'autorité presque absolue. Les mutineries étaient rares compte tenu de ces conditions, et quand elles survenaient, elles exigeaient trois choses.

**Un grief qui ne pouvait pas être exprimé.** Pas simplement un grief. Les marins avaient toujours des griefs. Ce qui déclenchait une mutinerie, c'était un grief sans canal : un capitaine qui n'écoutait pas les plaintes, une chaîne de commandement qui punissait le messager, un carré des officiers qui se réunissait porte close. Là où une plainte pouvait être faite et recevoir une réponse, même mauvaise, la pression avait un endroit où aller.

**Un chef.** Quelqu'un d'assez considéré pour que d'autres le suivent par-dessus bord. Généralement pas l'homme le plus bas à bord, mais un officier compétent ou un matelot chevronné qui avait conclu que la voie légitime lui était fermée.

**Un endroit où aller.** Une île, un port ami, une histoire plausible à raconter à l'Amirauté. Une mutinerie sans destination est un suicide, et les hommes ne s'engagent pas pour cela.

Retirez l'une des trois et le navire reste entier. Retirez la première et les deux autres ne se rassemblent jamais.

## La même anatomie dans un projet

Regardez maintenant un fork que vous connaissez.

Il y avait un grief : une direction que le mainteneur refusait d'envisager, une série de correctifs restée un an sans relecture, une décision de licence prise sans consultation, une question de gouvernance à laquelle on répondait par le silence. Il y avait un chef : un contributeur productif, avec sa propre réputation, qui avait essayé la voie légitime et l'avait trouvée fermée. Et il y avait un endroit où aller : un site d'hébergement, un nom, une poignée d'utilisateurs prêts à suivre, ce qui est trivialement disponible d'une façon dont une île ne l'a jamais été.

**La troisième condition est maintenant gratuite et la deuxième est courante, si bien que la seule variable qui détermine si un fork a lieu est la première.** Le grief avait-il un canal ?

Cela change la question. Nous avons tendance à demander, après un fork, qui avait raison dans le différend technique. C'est la mauvaise question, et souvent sans réponse. La bonne question est de savoir pourquoi le différend a dû être réglé par la sécession et non par la discussion, et la réponse est presque toujours que la discussion n'était pas disponible. Le mainteneur ne répondait pas aux courriels. Les décisions se prenaient sur un canal privé. La feuille de route vivait dans la tête d'une seule personne. Les contributeurs apprenaient ce qui avait été décidé en lisant le journal des commits.

## Pourquoi les projets communiquent trop peu

Rien de tout cela n'est de la malveillance. C'est l'état par défaut d'un petit groupe de gens qui sont bons en code et qu'on n'a jamais sélectionnés pour autre chose.

Écrire une décision et la défendre en public coûte cher, et la personne qui pourrait le faire est la même qui pourrait à la place corriger trois bogues dans le même temps. Un mainteneur ne vit pas le silence comme une défaillance de gouvernance ; il le vit comme du travail qui avance. Et le contributeur qui voulait une réponse ne fait pas remonter l'affaire, car il n'y a personne à qui la faire remonter ; il attend, ou part sans bruit, ou devient le chef de la prochaine mutinerie.

Le coût reste invisible jusqu'au fork, moment où il est énorme : effort divisé, bogues dupliqués, base d'utilisateurs déroutée, et deux projets trop petits chacun pour faire ce qu'un seul aurait pu faire.

## Ce qu'un navire a appris à faire

Les marines ont fini par comprendre cela, et leur remède n'a pas été d'être plus aimables. Il a été procédural. Un code écrit disant ce qu'un capitaine pouvait et ne pouvait pas faire. Un canal formel pour les plaintes, avec une voie définie vers le haut. Des rassemblements réguliers où l'état du navire était énoncé à voix haute. Le taux de mutinerie a baissé, non parce que les marins étaient devenus contents, mais parce que leur mécontentement avait un endroit où aller qui n'était pas par-dessus bord.

Les équivalents pour un projet sont sans éclat et connus. Des décisions publiques, sur la liste, avec leurs raisons. Un processus déclaré pour trancher un changement contesté, de sorte que perdre une discussion donne le sentiment de perdre une discussion plutôt que d'être ignoré. Le délai de relecture traité comme une métrique, car un correctif sans réponse est un grief qui accumule des intérêts. Une feuille de route qui existe ailleurs que dans un seul crâne. Et l'habitude de dire non à voix haute, ce qui est plus difficile que de ne rien dire et bien moins coûteux.

**Le désaccord n'est pas le problème. Le désaccord sans canal est le problème**, et le fork est ce que devient le désaccord quand le canal manque. Un projet qui veut rester entier n'a pas besoin d'accord. Il a besoin de parler plus que ses mainteneurs ne le feraient naturellement.

J'ai soutenu ailleurs que [les entreprises font défection là où les individus coopèrent](@/blog/2015-02-17-corporations-defect.md), parce que la structure supprime la rétroaction qui garde les comportements honnêtes. Un projet silencieux a supprimé la même rétroaction. Le fork est la rétroaction qui arrive en retard, et tout d'un coup.

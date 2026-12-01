+++
date = 2026-03-26
description = "Lorsqu'un menteur notoire affirme quelque chose, le théorème de Bayes montre que l'affirmation devient moins probable qu'avant. Un exemple chiffré, avec des leçons pour la propagande et les textes religieux."
slug = "bayes-theorem-liars"
title = "Pourquoi l'affirmation d'un menteur notoire réduit en fait la probabilité d'une thèse : une explication bayésienne"

[taxonomies]
tags = ["probabilités", "statistiques"]
+++

## L'intuition

La plupart des gens pensent que si quelqu'un affirme quelque chose, cela devrait au moins un peu augmenter notre croyance que c'est vrai : après tout, pourquoi le dirait-il si ce n'était pas vrai ? Mais le théorème de Bayes nous montre quelque chose de contre-intuitif : si la personne qui affirme est un menteur notoire, son affirmation peut en fait rendre la thèse *moins* probable qu'elle ne l'était avant qu'il ouvre la bouche.

## Un rappel rapide du théorème de Bayes

Le théorème de Bayes nous dit comment réviser nos croyances quand nous recevons une nouvelle preuve :

**P(A|B) = P(B|A) * P(A) / P(B)**

Où :

- **P(A|B)** est la probabilité que A soit vrai, sachant que nous avons observé B
- **P(B|A)** est la probabilité d'observer B si A était vrai
- **P(A)** est notre probabilité a priori que A soit vrai
- **P(B)** est la probabilité globale d'observer B

## Poser le problème

Soit une thèse C, et un menteur notoire L qui affirme que C est vraie.

Il nous faut déterminer :

- **P(C)** : notre croyance a priori que C est vraie avant que le menteur parle. Disons 50 % (nous n'en savons rien).
- **P(L dit C | C est vraie)** : la probabilité que le menteur affirme C si C était réellement vraie.
- **P(L dit C | C est fausse)** : la probabilité que le menteur affirme C si C était réellement fausse.

Voici l'idée clé : un menteur notoire est quelqu'un qui est *plus susceptible* de dire des choses fausses que des choses vraies. Donc :

- **P(L dit C | C est vraie)** = 0,2 (un menteur dit rarement la vérité)
- **P(L dit C | C est fausse)** = 0,8 (un menteur ment le plus souvent)

## Faire les calculs

Nous voulons **P(C est vraie | L dit C)**.

D'abord, calculons P(L dit C) :

```text
P(L says C) = P(L says C | C is true) * P(C) + P(L says C | C is false) * P(not C)
            = 0.2 * 0.5 + 0.8 * 0.5
            = 0.1 + 0.4
            = 0.5
```

Appliquons maintenant le théorème de Bayes :

```text
P(C is true | L says C) = P(L says C | C is true) * P(C) / P(L says C)
                         = 0.2 * 0.5 / 0.5
                         = 0.2
```

Nous partions d'une croyance de 50 % que C était vraie. Après que le menteur notoire a affirmé C, notre croyance **est tombée à 20 %**. L'appui du menteur est en réalité une preuve *contre* la thèse.

## Pourquoi c'est important

Ce résultat a de profondes implications dans le monde réel :

### Propagande et désinformation

Lorsqu'une source qui a un long passé de mensonges affirme quelque chose, les observateurs rationnels devraient traiter cette affirmation avec *plus* de scepticisme qu'auparavant, non avec moins. L'affirmation est entachée par sa source. Ce n'est pas un sophisme *ad hominem* : c'est un raisonnement probabiliste correct.

### L'inverse est tout aussi utile

Si un menteur notoire *dément* quelque chose, ce démenti est en fait une preuve *en faveur* de la chose. Si un régime autoritaire nie avoir commis des atrocités, et que ce régime a un long passé de mensonges, le démenti devrait renforcer votre croyance que ces atrocités ont eu lieu.

### Empiler les menteurs n'aide pas

Si plusieurs menteurs notoires affirment indépendamment la même chose, l'affirmation de chacun *réduit encore* la probabilité. Dix menteurs qui disent tous la même chose, ce n'est pas un renfort : ce sont dix éléments de preuve qui pointent *loin de* la thèse. Cela suppose que leurs affirmations sont indépendantes ; s'ils se concertent, cela revient pour l'essentiel à une seule affirmation d'une seule source.

### Textes et affirmations religieuses

Ce raisonnement s'applique directement aux textes religieux et aux affirmations de personnages religieux. Des textes religieux comme la Bible, le Coran et d'autres contiennent de nombreuses affirmations dont la fausseté a été démontrée : l'âge de la Terre, le déluge universel, le récit de la création, le soleil qui s'arrête, et bien d'autres. Ces textes ont, selon n'importe quel critère empirique, un bilan extrêmement médiocre quand il s'agit de dire vrai sur le monde physique.

Considérons maintenant ce qui se passe quand ces mêmes textes avancent des affirmations *infalsifiables* : l'existence de Dieu, une vie après la mort, une âme, un dessein divin, ou des miracles qui n'ont opportunément laissé aucune trace. Un observateur naïf dira : « eh bien, nous ne pouvons pas réfuter ces affirmations. » Mais le théorème de Bayes nous dit quelque chose de plus fort : le fait même qu'une source au bilan si médiocre soit celle qui avance ces affirmations est *une preuve contre elles*. Si la Bible se trompe de façon répétée en géologie, en biologie, en cosmologie et en histoire, ses assertions sur la métaphysique méritent *moins* de crédit, et non un passe-droit au seul motif qu'elles sont infalsifiables.

Il en va de même des autorités religieuses. Un prêtre, un rabbin ou un imam qui avance des affirmations manifestement fausses, sur l'histoire, sur la science, ou même sur le contenu de ses propres textes, s'établit comme une source peu fiable. Lorsque cette même personne affirme ensuite l'existence de Dieu ou la vérité de sa théologie, le théorème de Bayes nous dit que son affirmation devrait *abaisser* notre probabilité a posteriori, non l'élever. Plus ces sources peu fiables s'empilent derrière la même thèse, pire c'est, comme nous l'avons vu avec l'empilement de menteurs ci-dessus.

Ce n'est pas une preuve que Dieu n'existe pas. C'est une observation mathématique : les sources principales de l'affirmation se sont disqualifiées comme preuves *en sa faveur*. Si vos meilleurs témoins sont des menteurs notoires, les appeler à la barre dessert votre cause.

### La confiance est une affaire de théorie de l'information

Cette analyse montre que la confiance n'est pas une simple politesse sociale : elle a des conséquences mathématiques rigoureuses. La fiabilité d'une source détermine directement si ses déclarations fonctionnent comme une preuve *pour* ou *contre* ses affirmations. Les assertions d'une source parfaitement fiable poussent votre croyance vers 100 %. Celles d'une source parfaitement peu fiable la poussent vers 0 %. Et une source qui a raison exactement une fois sur deux ? Ses déclarations ne portent aucune information : vous pouvez les ignorer entièrement.

## Ce qu'il faut retenir

Le théorème de Bayes formalise ce que beaucoup de gens sentent intuitivement mais peinent à formuler : la crédibilité d'une source compte tout autant que le contenu de son affirmation. Qu'un menteur notoire affirme que quelque chose est vrai est, mathématiquement parlant, une preuve que c'est faux. La prochaine fois que quelqu'un ayant un passé de malhonnêteté avancera une affirmation audacieuse, souvenez-vous : le simple fait de l'avancer l'a rendue moins probable.

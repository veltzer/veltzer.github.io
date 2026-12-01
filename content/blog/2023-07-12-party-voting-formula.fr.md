+++
date = 2023-07-12
description = "Un parti qui vote comme le lui dicte un sondage en ligne devrait appliquer la règle du vainqueur unique quand il est petit et la proportionnelle quand il est grand. Une formule mélange les deux selon sa part des sièges."
slug = "party-voting-formula"
title = "Une formule de vote pour un parti qui prend ses ordres du public"

[taxonomies]
tags = ["démocratie-directe", "israël", "politique"]
+++

Supposons qu'un parti se présente à la Knesset avec une seule promesse : il n'a aucun programme propre, et à chaque vote il fera ce que le public lui dira de faire dans un sondage en ligne tenu avant le vote. C'est la voie la moins coûteuse vers la démocratie directe que je connaisse. Elle n'exige aucune révision constitutionnelle, aucune loi sur le référendum, l'autorisation de personne. Il suffit d'un parti prêt à n'être qu'un tuyau.

Dès qu'on essaie de construire le tuyau, on se heurte à une question technique qui se révèle intéressante : **comment un tel parti doit-il répartir ses sièges ?**

## Les deux réponses naïves

La première réponse naïve est la proportionnelle. Si le public a voté à 66 pour cent pour, alors 66 pour cent des membres du parti votent pour et 34 pour cent contre. Cela semble honnête. C'est aussi inutile quand le parti est petit. Un parti d'un seul siège ne peut pas se scinder ; un parti de trois sièges qui vote deux contre un a jeté un tiers du seul pouvoir qu'il possède, à chaque vote, pour toujours.

La seconde réponse naïve est le vainqueur unique. Si le public est pour, à n'importe quelle majorité, le parti tout entier vote pour. C'est ce que doit évidemment faire un petit parti : son unique siège doit aller là où va la majorité du public. Mais c'est faux quand le parti est grand. Un parti qui détiendrait les 120 sièges et voterait à l'unanimité sur une décision publique à 51 pour cent a effacé complètement les 49 pour cent, ce qui est exactement le genre d'aplatissement que l'exercice entier visait à abolir.

La bonne règle dépend donc de la taille du parti. Les petits partis doivent se comporter comme une voix unique, et un parti qui a grandi jusqu'à remplir la chambre doit se comporter comme le public lui-même.

## La formule

Deux données. Soit `v` la fraction du public favorable à la proposition, de 0 (personne) à 1 (tout le monde). Soit `s` la part des sièges du parti dans la chambre, de 0 (aucun siège) à 1 (les 120 sièges). Soit `round(v)` le verdict de la majorité : 1 si `v` vaut au moins un demi, 0 sinon.

La fraction du parti qui vote pour est alors :

```text
party_vote = round(v) * (1 - s) + v * s
```

et le nombre de membres qui votent pour est :

```text
n = round(120 * s * party_vote)
```

La formule est un mélange. Quand le parti est minuscule, `1 - s` est presque 1 et `s` presque 0, de sorte que le résultat est pour l'essentiel `round(v)` : le vainqueur emporte tout. Quand le parti est la chambre entière, `1 - s` vaut 0 et le résultat est exactement `v` : proportionnalité parfaite. Entre les deux, elle glisse en douceur de l'un à l'autre.

## Pourquoi elle reste entre 0 et 1

Cela compte, car une fraction de parti hors de cet intervalle n'a pas de sens.

La borne inférieure est facile. Chaque terme (`v`, `round(v)`, `s`, `1 - s`) est positif ou nul, donc la somme l'est aussi.

Pour la borne supérieure, distinguons selon la majorité. Si `v` vaut au moins un demi, alors `round(v)` vaut 1 et `party_vote = (1 - s) + v * s`. Comme `v` vaut au plus 1, cela vaut au plus `(1 - s) + s`, soit 1. Si `v` est inférieur à un demi, alors `round(v)` vaut 0 et `party_vote = v * s`, et le produit de deux nombres valant chacun au plus 1 vaut au plus 1.

**La règle ne demande donc jamais au parti d'émettre plus de votes qu'il n'en a.**

## Trois exemples détaillés

Prenons une proposition soutenue par les deux tiers du public, donc `v` vaut 0,6667.

**Un siège.** `s` vaut alors 1/120, soit environ 0,0083. La formule donne `1 * 0.9917 + 0.6667 * 0.0083`, soit environ 0,997. Le parti vote à l'unanimité pour. Le vainqueur emporte tout, comme doit le faire un siège unique.

**Soixante sièges.** `s` vaut alors 0,5. La formule donne `1 * 0.5 + 0.6667 * 0.5`, soit 0,8333. Cinquante des soixante membres votent pour et dix contre. Plus que proportionnel, moins qu'unanime : le parti est assez grand pour se permettre de représenter un peu la minorité, mais pas encore assez pour être l'électorat tout entier.

**Les 120 sièges.** `s` vaut alors 1. La formule donne `0 + 0.6667`, donc quatre-vingts membres votent pour et quarante contre. La chambre reproduit désormais exactement le public, ce qu'elle doit faire dès lors qu'elle *est* le public.

## Ce que la formule dit vraiment

Remarquez ce que la conception encode. Un petit tuyau doit maximiser son effet, car la raison d'être d'un petit parti est de faire passer la majorité du public par une porte que les autres partis gardent fermée. Un grand tuyau doit maximiser sa fidélité, car la raison d'être d'un grand parti est d'être le public dans la salle.

La transition entre les deux objectifs n'est pas une affaire de principe ; c'est une affaire d'arithmétique, et c'est l'arithmétique qui tranche ici. C'est la leçon générale que je tire de l'exercice. **La plupart des objections à la démocratie directe sont des objections à une mise en œuvre que personne ne s'est donné la peine de concevoir.** Concevez-en une et les objections deviennent des paramètres.

Il n'y a rien d'israélien dans la formule, hormis le nombre 120. Remplacez-le par la taille de n'importe quelle assemblée et le reste s'applique sans changement.

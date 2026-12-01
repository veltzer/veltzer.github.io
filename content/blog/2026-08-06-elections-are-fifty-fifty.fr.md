+++
date = 2026-08-06
description = "Une petite simulation : six sujets, chacun avec une majorité de 70 pour cent, répartis entre deux partis, et le vote tombe à cinquante-cinquante. Le regroupement détruit l'information."
slug = "elections-are-fifty-fifty"
title = "Pourquoi les élections finissent à cinquante-cinquante même quand chaque sujet a une majorité nette"

[taxonomies]
tags = ["politique", "statistiques", "probabilités"]
+++

Dans les démocraties installées, les élections ont l'habitude d'atterrir près du cinquante-cinquante. On l'explique par des histoires de polarisation, de médias, de partis qui courent après l'électeur médian. Je pense qu'il existe une explication plus simple et plus mécanique, qui n'exige aucune psychologie. Elle découle de l'arithmétique dès l'instant où l'on regroupe les sujets en partis.

## Le modèle

Prenons une population et six sujets. Sur chacun, le public n'est pas du tout divisé : soixante-dix pour cent partagent une opinion et trente pour cent l'autre. Chaque question a une majorité nette.

Formons maintenant deux partis. Le parti A adopte la position majoritaire sur trois des sujets et la position minoritaire sur les trois autres. Le parti B fait l'inverse. Chaque électeur examine les six sujets, compte combien de fois A est d'accord avec lui et combien de fois B l'est, et vote pour celui qui l'est le plus souvent. En cas d'égalité, il s'abstient.

Que se passe-t-il ?

## Le script

J'ai écrit cela il y a des années sous forme de petite simulation, parce que je ne me fiais à l'intuition ni dans un sens ni dans l'autre.

```python
#!/usr/bin/env python3
import random

issues_a = 3          # issues on which party A holds the majority view
issues_b = 3          # issues on which party B holds the majority view
majority = 0.7        # share of the public on the majority side of each issue
population = 100_000_000

for_a = for_b = 0
for _ in range(population):
    side = 0
    for _ in range(issues_a):
        side += 1 if random.random() < majority else -1
    for _ in range(issues_b):
        side -= 1 if random.random() < majority else -1
    if side > 0:
        for_a += 1
    elif side < 0:
        for_b += 1

print(f"for_a {for_a}")
print(f"for_b {for_b}")
```

Avec une population plus petite, deux cent mille électeurs, on obtient à peu près soixante-cinq mille voix pour A, soixante-cinq mille pour B et soixante-dix mille égalités. Répartissez les égalités comme vous voulez : le vote est à cinquante-cinquante, à un bruit près. Faites passer la majorité sur chaque sujet de soixante-dix à quatre-vingt-dix pour cent et le résultat ne bouge pas ; seul le nombre d'égalités augmente.

## Pourquoi

Le résultat est imposé par la symétrie. Le parti A gagne un électeur sur chacun de ses trois sujets majoritaires avec une probabilité de 0,7, et perd ce même électeur sur chacun des trois sujets majoritaires de B avec la même probabilité. Les deux moitiés du registre sont des images en miroir. Quelle que soit la distribution de scores que produit A, B produit la distribution inverse, et le vote attendu est exactement équilibré.

**La majorité sur chaque sujet est réelle, et elle s'annule complètement dès que les sujets sont regroupés.** Rien n'a changé dans le public. Soixante-dix pour cent des gens veulent toujours chaque chose. Mais ils veulent les six choses selon des combinaisons différentes, et un système à deux partis fait passer chaque combinaison par un unique choix binaire, où les combinaisons se somment à zéro.

Si les paquets sont inégaux, la symétrie se brise. Donnez à A trois sujets majoritaires et à B seulement deux, et A l'emporte à quelque chose comme cinquante-huit contre quarante-deux. Le cinquante-cinquante n'est donc pas une loi de la nature ; c'est ce qu'on obtient quand deux partis se sont partagé à peu près également les positions populaires. Et les partis feront exactement cela, car un parti qui détiendrait toutes les positions majoritaires gagnerait tout simplement, et son adversaire s'ajusterait jusqu'à ce que ce ne soit plus le cas.

## Ce que cela explique

Cela explique pourquoi les élections ressemblent à des tirages à pile ou face décidés la dernière semaine : quand l'espérance structurelle est équilibrée, le résultat est ce que le bruit du jour en fait.

Cela explique pourquoi le perdant de chaque élection est convaincu que le pays a perdu la tête, alors que le pays n'a pas bougé du tout. La moitié des électeurs ont perdu sur trois sujets qui leur tenaient à cœur et gagné sur trois qui leur importaient moins.

Et cela explique pourquoi [une élection n'extrait presque aucune information](@/blog/2026-08-14-fifty-fifty-elections-uninformative.md) sur ce que veut le public. L'information était là, soixante-dix pour cent sur chaque question, et le regroupement l'a détruite avant qu'elle n'atteigne l'urne.

Le modèle est un jouet. Les vrais sujets sont corrélés, les vrais électeurs les pondèrent inégalement, les vrais partis sont plus que deux listes de positions. Mais le mécanisme qu'il isole est présent dans toute élection réelle, et il vaut la peine de le voir à l'état pur : **un système qui pose une seule question sur six choses ne peut entendre la réponse à aucune d'elles.** Posez les six questions séparément et vous obtenez six majorités. Posez-les en paquet et vous obtenez une pièce de monnaie.

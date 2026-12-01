+++
date = 2013-07-21
description = "Une seule ligne, xset dpms force suspend, éteint les écrans tout de suite sans verrouiller la session. Les trois états d'alimentation, le piège de la touche Entrée, et comment l'associer à une touche."
slug = "monitors-to-sleep"
title = "Mettre ses écrans en veille depuis la ligne de commande"

[taxonomies]
tags = ["linux", "ligne-de-commande"]
+++

Le délai de l'économiseur d'écran est le mauvais outil pour une situation courante. Vous quittez votre bureau pour une heure, vous le savez, et vous ne voulez pas attendre que le minuteur d'inactivité s'en aperçoive. Vous ne voulez pas non plus verrouiller la session, parce qu'une compilation ou un téléchargement tourne et que vous voulez y jeter un oeil à votre retour sans taper de mot de passe. Vous voulez simplement des écrans éteints, maintenant.

X a la réponse depuis très longtemps, et elle tient en une ligne.

## La commande

```bash
xset dpms force suspend
```

Voilà toute l'astuce. DPMS est le standard de gestion de l'alimentation des écrans, `xset` est l'outil de réglage du serveur X, et `force` demande au serveur d'entrer immédiatement dans un état d'économie d'énergie au lieu d'attendre le minuteur. Les écrans s'éteignent en une seconde ou deux. Bougez la souris ou touchez une touche et ils reviennent.

Trois états peuvent être forcés, et celui qu'il vous faut dépend de l'écran :

```bash
xset dpms force standby
xset dpms force suspend
xset dpms force off
```

`standby` est le plus léger : l'écran s'éteint mais garde son électronique chaude et se réveille instantanément. `suspend` va plus profond et économise davantage. `off` fait ce que son nom dit, et certains écrans mettent quelques secondes à en revenir, parfois avec un agaçant scintillement de resynchronisation. **Sur les dalles plates modernes, les trois sont presque indiscernables**, donc j'utilise `suspend` comme compromis et je n'y pense plus.

## Voir ce qui est configuré

`xset q` affiche l'état actuel de tout ce que `xset` contrôle, y compris les minuteurs DPMS :

```bash
xset q | grep -A 3 DPMS
```

Vous verrez trois nombres : les durées d'inactivité, en secondes, au bout desquelles le serveur passe de lui-même en standby, suspend et off. Si DPMS apparaît désactivé, la commande `force` fonctionne quand même, mais rien ne se produira automatiquement. Pour activer le comportement automatique avec les minuteurs de votre choix :

```bash
xset dpms 600 900 1200
xset +dpms
```

Cela donne standby après dix minutes, suspend après quinze, off après vingt. `xset -dpms` le désactive de nouveau, ce que vous voulez quand vous regardez un film.

## Un petit piège

Si vous lancez la commande depuis un terminal et que l'écran ne s'éteint pas, la raison la plus probable est que le relâchement de la touche Entrée a compté comme une activité et a réveillé l'écran quelques millisecondes après qu'il s'est endormi. Le remède est de vous laisser un instant pour lâcher le clavier :

```bash
sleep 1; xset dpms force suspend
```

Vous trouverez cette formule exacte dans les alias shell de beaucoup de monde, et maintenant vous savez pourquoi.

## L'associer à une touche

Taper la commande, c'est très bien, mais le but était de ne plus y penser. Chaque environnement de bureau permet d'associer une commande shell à une touche. Dans GNOME, c'est dans les raccourcis clavier, raccourcis personnalisés ; dans KDE, c'est un raccourci personnalisé sous les actions de saisie ; dans tout gestionnaire de fenêtres qui lit un fichier de configuration, c'est une ligne dans ce fichier. Associez ceci :

```bash
sh -c 'sleep 1; xset dpms force suspend'
```

J'utilise une touche que je n'emploie jamais autrement, l'une des touches de fonction en trop que portent la plupart des claviers. Une pression, les écrans s'endorment, la machine continue de travailler, et rien n'est verrouillé.

## Pourquoi s'en soucier

Deux raisons, et aucune n'est de la vertu.

La première, c'est l'argent et la chaleur. Une paire de grands écrans consomme sensiblement d'électricité et chauffe la pièce, et il n'y a aucune raison de payer une lumière que personne ne regarde.

La seconde, c'est que c'est exactement le genre de chose pour laquelle une interface graphique est mauvaise. Il y a une boîte de dialogue d'économiseur d'écran, une autre pour l'alimentation, un écran de verrouillage, et aucun ne fait la chose simple : éteindre les écrans tout de suite. La ligne de commande le fait, en une ligne, et elle le faisait bien avant l'existence de ces dialogues. **Les vieux outils ne sont pas devenus obsolètes à l'arrivée des panneaux de configuration ; ils ont simplement cessé d'être mis en avant.**

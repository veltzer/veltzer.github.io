+++
date = 2013-01-13
description = "Un filet continu de xruns JACK a résisté à tous les remèdes habituels. latencytop a montré le pilote graphique nouveau qui retenait le noyau, et le pilote propriétaire NVIDIA y a mis fin."
slug = "nouveau-and-audio-latency"
title = "Le pilote libre Nouveau causait ma latence audio"

[taxonomies]
tags = ["linux", "audio", "matériel"]
+++

Ceci est une courte note qui consigne un diagnostic, parce qu'il m'a fallu du temps pour y arriver et que la cause n'était pas là où je cherchais.

## Le symptôme

L'audio à faible latence sous Linux, c'est faire tourner JACK avec un petit tampon, de sorte que le délai entre l'appui sur une touche d'un clavier MIDI et le son qui sort des enceintes soit de quelques millisecondes plutôt qu'un retard perceptible. Quand la machine ne suit pas, JACK signale un xrun : un tampon qui n'a pas été rempli à temps, ce qu'on entend comme un clic ou une coupure.

J'avais des xruns. Pas une tempête, mais un filet continu, et un filet suffit à rendre l'enregistrement impossible. J'avais vérifié tous les suspects habituels : un noyau temps réel, le groupe audio avec les bonnes limites dans `/etc/security/limits.d/`, les bons réglages de trames et de périodes dans `qjackctl`, pas de swap, pas de variation de fréquence du processeur. Rien n'y faisait.

## Trouver le coupable

L'outil qui m'a mis sur la voie est `latencytop`, qui montre quels chemins du noyau retiennent les processus et pendant combien de temps. Lancé en root pendant que JACK tournait :

```bash
sudo latencytop
```

Le premier fautif n'était ni la carte son, ni le disque, ni le réseau. C'était le pilote graphique. Le pilote libre `nouveau` pour les cartes NVIDIA passait de longs moments dans le noyau, les interruptions de fait bloquées, et le thread audio attendait derrière lui.

On peut observer la même chose de l'autre côté en surveillant le nombre de xruns dans JACK pendant qu'on agit à l'écran. Déplacer des fenêtres ou faire défiler une page web produisait des clics. Un bureau parfaitement immobile, non. **L'audio allait bien ; c'est le pilote graphique qui lui volait le temps dont il avait besoin.**

## Le remède

Remplacer `nouveau` par le pilote propriétaire NVIDIA. Sur l'Ubuntu de l'époque, c'est un seul paquet :

```bash
sudo apt-get install nvidia-current
sudo reboot
```

Assurez-vous ensuite que `nouveau` n'est pas chargé ; le paquet devrait le mettre sur liste noire, mais vérifiez :

```bash
lsmod | grep nouveau
```

Si cela n'affiche rien, le pilote libre a disparu. Les xruns sont partis avec lui. Même noyau, mêmes réglages JACK, même carte, zéro xrun pendant un après-midi de jeu.

## Ce qu'il faut en retenir

Je suis un homme du logiciel libre et je préférerais faire tourner le pilote libre. Mais pour cet usage précis, cette année-là, le pilote propriétaire faisait la différence entre une station audio utilisable et un jouet, et faire comme si de rien n'était m'aurait coûté la station.

Deux remarques plus générales.

D'abord, quand un processus temps réel est en retard, ne présumez pas que le problème vient de son propre sous-système. Tout ce qui retient le noyau trop longtemps retarde tout le reste, et le pilote graphique est un candidat de choix, car il fait beaucoup de travail en contexte d'interruption et il est écrit par des gens qui se soucient du nombre d'images par seconde plutôt que de votre tampon audio.

Ensuite, `latencytop` est l'outil fait pour cette question précise. Il ne vous dit pas que votre programme est lent ; il vous dit ce que votre programme attendait. C'est la question que l'on se pose vraiment quand on traque des xruns, et j'aurais aimé y penser en premier.

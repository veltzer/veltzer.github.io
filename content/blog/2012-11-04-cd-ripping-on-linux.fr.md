+++
date = 2012-11-04
description = "cdparanoia pour une lecture exacte, abcde pour l'étiquetage et l'encodage en FLAC, whipper avec AccurateRip pour les disques rayés : une extraction fidèle d'une étagère de CD, faite une fois pour toutes."
slug = "cd-ripping-on-linux"
title = "Extraire ses CD sous Linux sans rien perdre"

[taxonomies]
tags = ["linux", "audio", "ligne-de-commande"]
+++

J'ai fait un petit tour d'horizon des outils d'extraction de CD sous Linux, parce que je voulais convertir une étagère de disques une fois pour toutes, sans jamais y revenir, et que je voulais une copie fidèle plutôt que commode. Les outils se répartissent nettement selon deux questions : avec quelle exactitude ils lisent le disque, et dans quelle mesure ils se chargent de l'étiquetage et de l'encodage.

## La question de l'exactitude

Un CD ne se relit pas parfaitement. Les rayures et les caprices du lecteur font qu'une lecture naïve peut perdre ou mal lire des échantillons, et vous n'entendrez la différence que dans le passage calme où elle se remarque. L'outil qui résout ce problème est `cdparanoia`, qui relit les secteurs incertains jusqu'à en être sûr, et c'est le moteur sur lequel s'appuient la plupart des bons extracteurs.

Seul, il se contente d'extraire l'audio :

```bash
cdparanoia -B
```

L'option `-B` écrit un fichier WAV par piste. C'est lent, parce que être minutieux prend du temps, et c'est précisément le but.

## La question de la commodité

Personne ne veut d'un dossier de `track01.wav`. On veut des fichiers FLAC, étiquetés avec l'artiste, l'album et le titre, rangés dans des répertoires aux noms sensés. Plusieurs outils enveloppent `cdparanoia` et ajoutent cela :

- **abcde** (« A Better CD Encoder ») est un script shell qui fait toute la chaîne : lecture, recherche des métadonnées, encodage, étiquetage, nommage. Il se configure par un fichier texte et c'est ma recommandation pour la ligne de commande.
- **whipper** (anciennement morituri) est le choix du puriste de l'exactitude. Il compare son extraction à la base AccurateRip, de sorte qu'on vous dit si votre copie correspond à ce que des milliers d'autres personnes ont extrait du même pressage. Si vous tenez à une extraction démontrablement correcte, c'est celui-là.
- **Sound Juicer** est l'extracteur graphique de GNOME : on insère, on clique, c'est fait. Très bien pour un usage occasionnel, moins configurable.
- **Asunder** est un extracteur graphique léger, sans dépendances de bureau, idéal sur un système minimal.

## Sans perte ou avec perte

Extrayez en FLAC. C'est sans perte, donc une vraie copie du disque ; il s'étiquette proprement, et le disque dur ne coûte presque rien. Vous pourrez toujours transcoder le FLAC vers un format avec perte pour un téléphone plus tard ; on ne récupère jamais ce qu'un encodage avec perte a jeté. Extraire directement en MP3 ou en AAC, c'est faire une fois la lecture lente et minutieuse, puis jeter l'essentiel de ce qu'elle a récupéré, ce qui annule l'effort.

## La chaîne que j'ai retenue

```bash
sudo apt-get install abcde flac cd-discid
# edit ~/.abcde.conf: set OUTPUTTYPE=flac and a naming scheme
abcde -o flac
```

`abcde` lit le disque via `cdparanoia`, cherche l'album pour les étiquettes, encode chaque piste en FLAC et les range sous `Artiste/Album/`. Une commande par disque, une copie fidèle à l'arrivée, et rien à refaire quand vous changez de téléphone ou de lecteur. Réglez-le une fois dans `~/.abcde.conf` et l'étagère se vide toute seule, un disque après l'autre.

Si un disque est précieux et rayé, passez `whipper` sur celui-là et vérifiez-le avec AccurateRip. Pour tout le reste, `abcde` vers FLAC est le bon compromis entre soin et facilité.

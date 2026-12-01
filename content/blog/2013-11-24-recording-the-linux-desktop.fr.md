+++
date = 2013-11-24
description = "recordMyDesktop, ffmpeg x11grab, SimpleScreenRecorder et OBS comparés, plus la commande ffmpeg que j'utilise. La règle : enregistrer vite en x264 ultrafast, compresser dans un second passage."
slug = "recording-the-linux-desktop"
title = "Enregistrer son bureau sous Linux : les outils et la commande que j'utilise"

[taxonomies]
tags = ["linux", "vidéo"]
+++

Enregistrer l'écran est l'une de ces tâches avec trop d'outils et trop peu de conseils sur celui à choisir. Voici le tour d'horizon, classé selon l'usage réel que j'en fais, et la commande unique qui couvre l'essentiel de mes besoins.

## Les outils

**recordMyDesktop** a longtemps été la réponse par défaut. Il enregistre une fenêtre ou tout l'écran dans un fichier Ogg Theora, a une petite interface GTK, et c'est facile. Ses défauts : l'encodage est lent, il tend à perdre des images sur un écran chargé, et il produit un format malcommode partout sauf sous Linux. Correct pour une démonstration rapide ; pénible pour tout ce qui est plus long.

**ffmpeg avec x11grab** est la réponse généraliste. `ffmpeg` peut lire directement le serveur X comme périphérique d'entrée, encoder vers n'importe quoi, et capter l'audio en même temps. Il n'a pas d'interface, ce qui est soit son principal défaut soit sa principale vertu, et c'est ce qu'appellent en dessous la plupart des outils plus aimables.

**SimpleScreenRecorder** est l'outil que je recommande à ceux qui veulent une fenêtre avec des boutons. Il est vraiment simple, il enregistre une région, une fenêtre ou tout l'écran, il capte PulseAudio et JACK, il affiche la fréquence d'images obtenue pendant l'enregistrement, et il a été écrit par quelqu'un qui tenait à ne pas perdre d'images sous charge. Si vous enregistrez souvent et ne voulez pas retenir des options, installez-le et arrêtez de lire.

**OBS Studio** est un outil de diffusion qui enregistre aussi. Il compose des scènes à partir de plusieurs sources, un écran, une webcam, une image, une surimpression de texte, et bascule de l'une à l'autre en direct. C'est le bon choix pour un cours avec un visage dans un coin, et c'est excessif pour montrer à quelqu'un quel menu cliquer.

## L'audio

Quel que soit l'outil, la question audio est la même : voulez-vous le microphone, le son que joue la machine, ou les deux ? Avec PulseAudio, les deux sont des sources. Votre microphone apparaît sous son propre nom ; la sortie de la machine apparaît comme un *monitor* du périphérique de sortie. Listez-les :

```bash
pactl list short sources
```

Quelque chose comme `alsa_output.pci-0000_00_1b.0.analog-stereo.monitor` est le son que fait la machine ; l'entrée sans `.monitor` est le microphone. Pour une démonstration commentée, on veut généralement le microphone seul ; pour enregistrer un appel vidéo ou un jeu, le monitor.

## La commande

Voici ce que je lance pour un enregistrement plein écran simple avec commentaire :

```bash
ffmpeg -f x11grab -framerate 30 -video_size 1920x1080 -i :0.0 \
       -f pulse -i default \
       -c:v libx264 -preset ultrafast -crf 18 \
       -c:a aac -b:a 128k \
       screencast.mkv
```

Ligne par ligne. La première entrée est l'affichage X, à trente images par seconde et à la taille de l'écran entier ; pour enregistrer une région, donnez une taille plus petite et ajoutez le décalage, `-i :0.0+100,200`. La seconde entrée est la source par défaut de PulseAudio, qui est votre microphone sauf changement ; mettez-y plutôt un nom de monitor pour capter la sortie de la machine. La vidéo est encodée en x264 avec le préréglage le plus rapide, ce qui est le point important : **l'encodeur doit suivre l'écran en temps réel, et la qualité se récupère plus tard.** `crf 18` est une haute qualité ; le fichier sera gros. L'audio est en AAC. Le conteneur est Matroska parce qu'il survit à un enregistrement interrompu ; un MP4 mal fermé est un fichier cassé.

Arrêtez avec `q` dans le terminal, pas avec Ctrl-C, pour que le fichier soit finalisé.

## Le second passage

Le préréglage rapide produit de gros fichiers. Une fois l'enregistrement terminé, il n'y a plus de contrainte de temps réel, donc réencodez à loisir :

```bash
ffmpeg -i screencast.mkv -c:v libx264 -preset slow -crf 23 -c:a copy screencast.mp4
```

Cela prend un moment et produit quelque chose d'une fraction de la taille, dans un conteneur que tous les lecteurs et tous les sites acceptent. N'essayez pas d'y arriver en une seule étape ; enregistrer et compresser ont des exigences opposées, et l'enregistrement est ce qu'on ne peut pas refaire.

## Ce que je dirais à un débutant

Installez SimpleScreenRecorder si vous voulez des boutons. Apprenez la commande `ffmpeg` si vous voulez quelque chose de scriptable. Ne sortez OBS que lorsqu'il faut composer plus d'une source. Et quoi que vous utilisiez, enregistrez vite et compressez après, car l'image que vous perdez en encodant magnifiquement est perdue pour de bon.

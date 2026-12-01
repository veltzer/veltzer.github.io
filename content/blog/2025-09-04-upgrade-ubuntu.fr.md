+++
date = 2025-09-04
description = "Quand l'outil de mise à niveau d'Ubuntu échoue, comme pour plucky (25.04), mettez à niveau à la main : écartez les dépôts tiers, pointez ubuntu.sources vers la nouvelle version et lancez dist-upgrade."
slug = "upgrade-ubuntu"
title = "Comment mettre à niveau Ubuntu sans leur outil de mise à niveau"

[taxonomies]
tags = ["ubuntu", "linux", "administration-système"]
+++

## Le problème de la mise à niveau

Le cœur du problème, c'est que parfois, quand on tente de mettre à niveau ubuntu, la mise à niveau échoue.
C'est ce qui m'est arrivé en essayant de passer à `plucky (25.04)`. L'outil échouait tout simplement, et
j'ai essayé d'attendre en espérant qu'ubuntu corrige le bogue. Pas de chance. Finalement,
j'ai décidé de faire la mise à niveau moi-même, à la main, et cela a marché comme un charme.

## La solution : la mise à niveau manuelle

### Se synchroniser

La première chose à faire est de se synchroniser avec la version précédente :

```sh
$ sudo apt update
$ sudo apt dist-upgrade
```

### Désactiver les dépôts tiers

La suite consiste à désactiver à la main toute source de paquets non ubuntu dans `/etc/apt/sources.list.d`.
Je crée en général simplement un dossier `/etc/apt/sources.list.moved` et j'y déplace tout sauf ubuntu.

### Pointer la source ubuntu vers la nouvelle distribution

Mettez à jour `/etc/apt/sources.list.d/ubuntu.sources` avec le contenu suivant (remplacez le nom de votre distribution) :

```txt
Enabled: yes
Types: deb
URIs: http://us.archive.ubuntu.com/ubuntu
Suites: plucky plucky-updates plucky-security plucky-backports
Components: main restricted universe multiverse
Architectures: amd64
Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg
```

### Mettre à niveau et résoudre tous les problèmes

```sh
$ sudo apt update
$ sudo apt dist-upgrade
```

Vous devrez résoudre des problèmes en chemin, mais ce sont des choses classiques.

### Redémarrer

Et c'est tout.

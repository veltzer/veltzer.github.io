+++
date = 2011-06-19
description = "Construire une prison chroot à la main : copier le binaire et les bibliothèques que nomme ldd, ajouter des nœuds de périphérique, l'exécuter sans privilèges. Le faire une fois montre exactement ce qu'ajoutent les conteneurs."
slug = "a-simple-chroot-jail"
title = "Une prison chroot simple pour une seule application"

[taxonomies]
tags = ["linux", "sécurité", "administration-système"]
+++

Parfois, on veut faire tourner un programme dans une boîte, pour que, s'il est compromis, il ne puisse pas voir le reste du système de fichiers. Le plus ancien outil d'Unix pour cela est `chroot`, qui change ce qu'un processus croit être le répertoire racine. Ce n'est pas un conteneur, et ce n'est pas une frontière de sécurité face à un attaquant déterminé qui a les droits root, mais pour confiner un service dans un petit monde à lui, c'est simple et cela fonctionne. Voici comment en construire une à la main, ce qui vaut la peine d'être fait une fois pour comprendre ce que les outils plus sophistiqués font à votre place.

## Choisir une racine et trouver les dépendances

Disons que le programme est `/usr/bin/myapp`. La prison est simplement un répertoire qui deviendra son `/` :

```bash
sudo mkdir -p /jail/{bin,lib,lib64,etc,dev,usr/bin}
```

Le programme ne s'exécutera pas sans les bibliothèques partagées auxquelles il est lié. Demandez à l'éditeur de liens dynamique lesquelles ce sont :

```bash
ldd /usr/bin/myapp
```

Cela affiche chaque bibliothèque et son chemin. Copiez le binaire et toutes les bibliothèques citées dans la prison, en conservant les mêmes chemins :

```bash
sudo cp /usr/bin/myapp /jail/usr/bin/
for lib in $(ldd /usr/bin/myapp | grep -o '/[^ ]*'); do
    sudo cp --parents "$lib" /jail/
done
```

`cp --parents` recrée l'arborescence sous `/jail`, de sorte qu'une bibliothèque de `/lib/x86_64-linux-gnu/` atterrit au bon endroit dans la prison. Tout le truc est là : le programme emprisonné cherche ses bibliothèques aux mêmes chemins, et ces chemins existent désormais dans la boîte.

## Un shell pour explorer

Pendant la mise en place de la prison, vous voulez un shell à l'intérieur pour tester. Un shell ordinaire comme bash entraîne de nombreuses bibliothèques. `sash`, le shell autonome, est compilé statiquement et contient des commandes courantes, de sorte qu'il n'a besoin de rien d'extérieur :

```bash
sudo apt-get install sash
sudo cp /bin/sash /jail/bin/
```

Vous pouvez maintenant entrer dans la prison et vérifier que le monde du programme est complet :

```bash
sudo chroot /jail /bin/sash
```

Si une commande se plaint à l'intérieur qu'un fichier manque, ce fichier est une dépendance que vous n'avez pas encore copiée.

## Nœuds de périphérique

Beaucoup de programmes ont besoin au moins de `/dev/null`, et certains de `/dev/zero` et `/dev/urandom`. Ce ne sont pas des fichiers ordinaires ; recréez-les avec `mknod` :

```bash
sudo mknod -m 666 /jail/dev/null c 1 3
sudo mknod -m 666 /jail/dev/zero c 1 5
sudo mknod -m 644 /jail/dev/urandom c 1 9
```

Les nombres sont les numéros majeur et mineur des périphériques en mode caractère, les mêmes que ceux du vrai `/dev`.

## Exécuter le programme en prison

```bash
sudo chroot /jail /usr/bin/myapp
```

Le processus voit désormais `/jail` comme sa racine. Il ne peut pas ouvrir le `/etc/passwd` de l'hôte, ne peut pas lire votre répertoire personnel, ne peut pas errer dans le système de fichiers, car vu de l'intérieur, rien de tout cela n'existe.

## Ce qu'un chroot n'est pas

Soyons honnêtes sur les limites, car on fait souvent à chroot une confiance qu'il ne mérite pas.

- **Un processus exécuté en root peut s'évader d'un chroot.** C'est un confinement qui réduit l'exposition accidentelle et contient un service sans privilèges, pas un bac à sable contre un attaquant root. Exécutez le programme emprisonné avec un utilisateur sans privilèges.
- Il partage le noyau, le réseau et la table des processus de l'hôte. Il cache le système de fichiers, et rien d'autre.
- Tenir à jour les bibliothèques copiées est votre affaire. Un correctif de sécurité d'une bibliothèque de l'hôte n'atteint pas la copie à l'intérieur de la prison tant que vous ne la recopiez pas.

C'est exactement pourquoi les conteneurs existent : sur la même idée, ils ajoutent des espaces de noms pour le réseau, les processus et les utilisateurs, ainsi qu'un outil qui gère le système de fichiers à votre place. Construisez le chroot une fois à la main et la valeur qu'apporte le conteneur devient évidente, car vous aurez senti chaque lacune qu'il comble.

+++
date = 2012-08-12
description = "Les paquets de Debian peuvent être retéléchargés ; vos décisions, non. Trois commandes les sauvegardent : un tar de /etc plus les sélections de dpkg et d'update-alternatives."
slug = "backing-up-debian-configuration"
title = "Sauvegarder la configuration d'un système Debian, pas ses octets"

[taxonomies]
tags = ["linux", "debian", "administration-système"]
+++

La plupart des conseils de sauvegarde disent de copier ses fichiers. C'est juste pour vos données, mais c'est le mauvais modèle pour le système lui-même. Une installation Debian ou Ubuntu est presque entièrement reconstructible depuis l'archive : les paquets sont là, prêts à être réinstallés. Ce qui n'est pas reconstructible, c'est le petit ensemble de décisions que vous avez prises, et c'est cela qu'une sauvegarde système devrait capturer. Trois choses suffisent à reconstruire la personnalité d'une machine.

## Les trois commandes

```bash
# 1. The configuration you edited: everything under /etc.
sudo tar --create --bzip2 --absolute-names \
    --file "/tmp/etc.$HOSTNAME.tar.bz2" /etc
cp "/tmp/etc.$HOSTNAME.tar.bz2" "$FOLDER"
sudo rm "/tmp/etc.$HOSTNAME.tar.bz2"

# 2. Which packages are installed. Any user can run this.
dpkg --get-selections > "$FOLDER/dpkg_selections.$HOSTNAME.txt"

# 3. Which alternative each choice points at (editor, java, and so on).
update-alternatives --get-selections > "$FOLDER/alternatives.$HOSTNAME.txt"
```

Fixez `FOLDER` à l'endroit où vivent vos sauvegardes avant de lancer le tout.

## À quoi sert chaque ligne

**Le tar de `/etc`** capture la configuration que vous avez réellement touchée : réglages réseau, fstab, clés et configuration ssh, tâches cron, configuration de paquets que vous avez éditée. C'est la partie irremplaçable, car c'est celle que l'on ne peut pas télécharger. `--bzip2` la compresse, et `--absolute-names` garde la barre oblique initiale pour que vous sachiez que ce sont des chemins absolus ; extrayez avec discernement plutôt que dans un `/` en service. La construction dans `/tmp` suivie d'une copie sert à assembler l'archive sur un disque local rapide avant qu'elle n'atterrisse là où pointe `FOLDER`, qui peut être un partage réseau lent. Le `sudo` est là parce qu'une grande part de `/etc` n'est lisible que par root.

**`dpkg --get-selections`** écrit la liste complète des paquets installés. C'est le manifeste de tout ce que vous avez ajouté à l'installation de base, et il est minuscule, car ce sont des noms plutôt que des contenus.

**`update-alternatives --get-selections`** enregistre vers quel programme chaque alternative se résout, de sorte qu'après une restauration `editor` soit toujours l'éditeur que vous avez choisi et `java` le JDK que vous entendiez.

## Restaurer

Sur une installation neuve de la même version, restaurez dans le même ordre :

```bash
# Reinstall the same set of packages.
sudo dpkg --set-selections < dpkg_selections.$HOSTNAME.txt
sudo apt-get dselect-upgrade

# Restore the alternatives.
sudo update-alternatives --set-selections < alternatives.$HOSTNAME.txt

# Put back the configuration, carefully, into a mounted target
# rather than over your running /etc.
sudo tar --extract --bzip2 --file etc.$HOSTNAME.tar.bz2 -C /mnt/newroot
```

La seule précaution concerne la dernière étape. Ne décompressez pas `/etc` directement sur un système en marche sans regarder ; extrayez vers une cible montée, ou un répertoire de travail, et recopiez les fichiers que vous voulez vraiment. Les versions de paquets évoluent, et une configuration d'une version plus ancienne peut dérouter un démon plus récent.

## Pourquoi c'est mieux qu'une image disque

Une image disque est plus volumineuse, liée au matériel exact et à la disposition des partitions, et capture beaucoup de choses qui ne vous importent pas. Ces trois fichiers font quelques mégaoctets, sont lisibles par un humain, survivent à un changement de matériel, et vous laissent reconstruire sur une version plus récente en lisant les différences plutôt qu'en les combattant. Les octets du système sont le problème de Debian. Les décisions sont les vôtres, et les décisions sont tout ce qu'il vous faut conserver.

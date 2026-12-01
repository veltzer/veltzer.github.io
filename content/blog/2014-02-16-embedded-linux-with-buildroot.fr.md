+++
date = 2014-02-16
description = "Buildroot transforme un fichier de configuration en chaîne d'outils, chargeur d'amorçage, noyau et système de fichiers racine, de façon reproductible. Un tour du defconfig à l'ajout d'un paquet, et quand Yocto vaut mieux."
slug = "embedded-linux-with-buildroot"
title = "Buildroot est le chemin le plus rapide d'une carte nue à un Linux qui démarre"

[taxonomies]
tags = ["linux", "systèmes-embarqués"]
+++

Un système Linux embarqué, ce sont quatre choses : une chaîne d'outils de compilation croisée, un chargeur d'amorçage, un noyau, et un système de fichiers racine contenant exactement les programmes dont vous avez besoin et rien d'autre. On peut assembler chacun à la main. On l'a fait pendant des années, et chacun a écrit un tas de scripts shell que lui seul comprenait. Buildroot est ce tas de scripts fait une fois, proprement, pour tout le monde.

**Buildroot prend un fichier de configuration et produit chacune de ces quatre choses, de façon reproductible, à partir des sources.** Cet article est le tour le plus court que je puisse donner de son fonctionnement.

## L'obtenir

Téléchargez une archive de version ou clonez le dépôt, et décompressez-la quelque part où il y a beaucoup d'espace disque. Les constructions sont volumineuses, car la chaîne d'outils est elle aussi compilée depuis les sources.

```bash
wget https://buildroot.org/downloads/buildroot-2014.02.tar.gz
tar xzf buildroot-2014.02.tar.gz
cd buildroot-2014.02
```

Il vous faut les outils habituels de l'hôte : un compilateur C, `make`, `patch`, `wget`, et les en-têtes de développement de `ncurses` si vous voulez l'interface à menus. Buildroot les vérifie et vous dit ce qui manque.

## Partir d'un defconfig

Buildroot fournit une configuration par défaut pour de nombreuses cartes courantes. Listez-les :

```bash
make list-defconfigs
```

Choisissez celle qui est la plus proche de votre matériel et chargez-la. Pour un Raspberry Pi, par exemple :

```bash
make raspberrypi_defconfig
```

Cela écrit un fichier `.config` à la racine de l'arbre. Tout ce qui suit le lit. Si votre carte n'est pas dans la liste, partez de la plus proche parente et changez l'architecture et les réglages du noyau ; c'est encore bien moins de travail que de partir de rien.

## Ajuster avec menuconfig

```bash
make menuconfig
```

Le menu est le même que celui du noyau, et il est organisé selon les quatre composants ci-dessus :

- **Target options** : architecture, variante de processeur, ABI en virgule flottante.
- **Toolchain** : en construire une depuis les sources, ou pointer vers une chaîne externe que vous avez déjà. La construction prend plus de temps une fois ; la voie externe est plus rapide, mais vous héritez de ses choix de bibliothèque C et d'en-têtes du noyau.
- **Kernel** : quelle version, quel defconfig, s'il faut construire un device tree.
- **Bootloader** : U-Boot, Barebox, ou aucun si la carte a le sien.
- **Target packages** : les logiciels qui vont dans le système de fichiers racine. Busybox est activé par défaut et vous donne un shell et les utilitaires standards dans un petit binaire. Tout le reste est optionnel.
- **Filesystem images** : ext4, squashfs, une archive tar, un initramfs.

Enregistrez et quittez. Le fichier `.config` est le seul état, alors gardez-le sous gestion de versions.

## Construire

```bash
make
```

Allez faire autre chose. La première construction télécharge toutes les archives de sources, construit la chaîne d'outils, puis le noyau, puis chaque paquet, puis assemble le système de fichiers racine et l'empaquette en image. Les constructions suivantes sont incrémentales et beaucoup plus rapides.

Quand c'est fini, tout ce que vous voulez est dans un seul répertoire :

```text
output/images/
```

Vous y trouverez l'image du noyau, le blob du device tree le cas échéant, le chargeur d'amorçage, et le système de fichiers racine dans le format que vous avez choisi. Les écrire sur une carte SD ou les flasher sur la carte dépend de la carte, et le defconfig est généralement accompagné d'un `readme.txt` dans `board/<vendor>/<board>/` qui explique comment.

## Ajouter un paquet

Supposons que vous ayez besoin d'un programme que Buildroot ne connaît pas. Chaque paquet est un répertoire sous `package/` avec deux fichiers. Un `Config.in` qui l'ajoute au menu :

```text
config BR2_PACKAGE_HELLO
	bool "hello"
	help
	  A small example program.
```

et un `hello.mk` qui dit d'où vient le source et comment le construire :

```makefile
HELLO_VERSION = 1.0
HELLO_SITE = http://example.org/downloads
HELLO_LICENSE = GPL-2.0

$(eval $(autotools-package))
```

Si le programme utilise autotools, cette dernière ligne est toute la recette de construction. Il existe des équivalents pour CMake, les Makefile simples, les paquets Python et quelques autres. Ajoutez une ligne `source "package/hello/Config.in"` à `package/Config.in`, lancez `make menuconfig`, cochez la case, et reconstruisez.

## Buildroot ou Yocto

L'autre option sérieuse est Yocto, et la comparaison tient en une question : **s'agit-il d'un produit ou d'une famille de produits ?**

Buildroot construit une image à partir d'une configuration. Il est simple à comprendre, tout est du `make` et du Kconfig ordinaires, un nouveau venu est productif en une journée, et reconstruire de zéro est la réponse à la plupart des problèmes. Il ne gère pas les paquets binaires, ne gère pas plusieurs images qui partagent des couches, et si vous changez substantiellement la configuration, vous reconstruisez tout.

Yocto construit un dépôt de paquets et en compose des images. Il gère les familles de produits, les mises à jour et les couches de support des fabricants, et sa courbe d'apprentissage se mesure en semaines. Pour une équipe qui livre une gamme d'appareils apparentés, c'est le bon outil. Pour une carte, une image, et une personne qui veut la voir démarrer cet après-midi, c'est beaucoup de machinerie à trimballer.

Je prends d'abord Buildroot et je ne change que lorsque le projet prouve qu'il lui faut davantage. La plupart n'en arrivent jamais là.

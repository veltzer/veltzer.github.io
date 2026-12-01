+++
date = 2012-09-30
description = "Les boîtes de dialogue d'affichage oublient votre disposition et devinent de nouveau à chaque fois. xrandr fait depuis le shell tout ce qu'elles font, et un court script enregistre chaque disposition en une seule commande."
slug = "xrandr-without-the-gui"
title = "Réglez vos écrans avec xrandr une fois pour toutes et n'ouvrez plus jamais la boîte de dialogue d'affichage"

[taxonomies]
tags = ["linux", "ligne-de-commande"]
+++

Chaque environnement de bureau possède une boîte de dialogue de réglage de l'affichage, et chacune souffre du même défaut : elle oublie. Vous branchez le portable au projecteur, la boîte devine de travers, vous corrigez à la main, vous débranchez, et la semaine suivante tout recommence. La disposition que vous voulez est toujours la même. L'outil qui la règle devrait être une commande, pas une conversation.

**Tout ce que fait la boîte de dialogue, `xrandr` le fait depuis le shell, et une commande peut être enregistrée.** En voici assez pour ne plus toucher à la boîte de dialogue.

## Voir ce que vous avez

```bash
xrandr --query
```

La sortie liste chaque sortie que connaît la carte graphique, indique si quelque chose y est branché, et donne les modes pris en charge par chaque écran connecté, le mode courant étant marqué d'un astérisque et le mode préféré d'un signe plus. Un portable typique affiche quelque chose comme :

```text
LVDS1 connected 1366x768+0+0 (normal left inverted right x axis y axis) 344mm x 194mm
   1366x768       60.0*+
   1024x768       60.0
VGA1 connected 1920x1080+1366+0 (normal left inverted right x axis y axis) 510mm x 287mm
   1920x1080      60.0*+
   1280x1024      60.0
HDMI1 disconnected (normal left inverted right x axis y axis)
```

Les noms à gauche (`LVDS1`, `VGA1`, `HDMI1`) sont ceux auxquels toutes les autres commandes se réfèrent. Ils sont stables pour une machine donnée, ce qui rend possible un script enregistré.

## Choisir un mode

Pour placer une sortie à une résolution précise :

```bash
xrandr --output VGA1 --mode 1920x1080
```

Pour lui laisser prendre le mode que l'écran annonce comme préféré, ce qui est presque toujours le bon choix :

```bash
xrandr --output VGA1 --auto
```

Pour éteindre une sortie, ce que vous voulez pour la dalle du portable quand le capot est fermé :

```bash
xrandr --output LVDS1 --off
```

## Les disposer

La position est relative à une autre sortie :

```bash
xrandr --output VGA1 --auto --right-of LVDS1
```

Les variantes sont `--left-of`, `--above` et `--below`. Pour une présentation, on préfère généralement que le projecteur reproduise l'écran du portable :

```bash
xrandr --output VGA1 --auto --same-as LVDS1
```

La recopie ne fonctionne proprement que si les deux écrans tournent dans le même mode ; il peut donc valoir la peine d'en imposer un commun avec `--mode` sur les deux. Et quand un écran est monté à l'envers :

```bash
xrandr --output VGA1 --rotate left
```

Tout cela se combine en une seule commande, et une seule vaut mieux que plusieurs, car le serveur X se reconfigure une fois au lieu de clignoter à travers des états intermédiaires :

```bash
xrandr --output LVDS1 --auto --output VGA1 --auto --right-of LVDS1 --output HDMI1 --off
```

## Enregistrer les dispositions que vous utilisez

Voici maintenant le but de l'exercice. Mettez les dispositions que vous utilisez réellement dans un script, une fonction par situation :

```bash
#!/bin/bash
# screens.sh - set a known display layout

set -e

home() {
	xrandr --output LVDS1 --auto \
	       --output VGA1 --auto --right-of LVDS1 \
	       --output HDMI1 --off
}

laptop() {
	xrandr --output LVDS1 --auto \
	       --output VGA1 --off \
	       --output HDMI1 --off
}

projector() {
	xrandr --output LVDS1 --mode 1024x768 \
	       --output VGA1 --mode 1024x768 --same-as LVDS1
}

case "$1" in
	home|laptop|projector) "$1" ;;
	*) echo "usage: $0 home|laptop|projector" >&2; exit 1 ;;
esac
```

Rendez-le exécutable et mettez-le dans votre PATH. Dès lors, tout le rituel se résume à :

```bash
screens.sh projector
```

Associez les cas courants à des touches dans votre gestionnaire de fenêtres et vous n'aurez même plus besoin du terminal.

## Pourquoi ne pas laisser le bureau s'en charger

Parce qu'il ne peut pas savoir ce que vous voulez. Un environnement de bureau voit un nouvel écran et doit deviner : recopier ou étendre, de quel côté, à quelle résolution. Sa supposition est une valeur par défaut, et les valeurs par défaut sont faites pour ceux qui n'ont pas encore décidé. Vous, vous avez décidé. Vous avez trois ou quatre dispositions et vous savez laquelle vous voulez rien qu'en regardant la pièce.

**Une décision déjà prise devrait tenir en une commande, et une commande, on peut la nommer, la ranger, la versionner et la lier à une touche.** La boîte de dialogue n'offre rien de tout cela. Elle propose une nouvelle supposition à chaque fois, et vous demande de la corriger à la souris.

Le script ci-dessus fait une vingtaine de lignes. Il m'a fait gagner plus de minutes que n'importe quoi d'autre de cette taille.

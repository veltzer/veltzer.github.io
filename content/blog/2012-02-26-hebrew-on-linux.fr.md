+++
date = 2012-02-26
description = "Tout ce qu'il faut pour l'hébreu sous Linux, au même endroit : disposition de clavier et touche de bascule, polices, texte de droite à gauche dans les terminaux, orthographe, LibreOffice, et ce qui reste pénible."
slug = "hebrew-on-linux"
title = "L'hébreu sous Linux : visite pratique"

[taxonomies]
tags = ["linux", "hébreu"]
+++

L'hébreu fonctionne sous Linux, et fonctionne depuis des années, mais les pièces sont éparpillées et personne ne vous en remet la liste. Voici la liste que j'aurais aimé qu'on me remette : le clavier, les polices, le texte de droite à gauche dans des endroits qui n'ont jamais été conçus pour cela, et l'orthographe.

## Le clavier

Il vous faut deux dispositions, une touche pour passer de l'une à l'autre, et un indicateur pour savoir dans laquelle vous êtes. Sur n'importe quel bureau moderne, c'est une boîte de dialogue de réglages, mais c'est aussi une simple commande, utile dans un gestionnaire de fenêtres qui n'a pas de boîte de dialogue :

```bash
setxkbmap -layout "us,il" -option "grp:alt_shift_toggle,grp_led:scroll"
```

Alt+Maj bascule la disposition, et le voyant Arrêt défil vous indique quand vous êtes en hébreu. Mettez la commande dans votre fichier de démarrage X et elle survit aux ouvertures de session. Si vous préférez une autre touche de bascule, `man xkeyboard-config` liste les options `grp:` ; la variante Verr. maj. est prisée de ceux qui ne s'en servent jamais.

La disposition israélienne standard place les lettres là où les plaçait une machine à écrire hébraïque. La disposition `il` a aussi une variante `phonetic` pour ceux qui n'ont jamais appris cet agencement et préfèrent avoir l'alef sous le A.

## Les polices

Les polices par défaut de la plupart des distributions incluent DejaVu, qui contient l'hébreu : le texte s'affiche donc. Mais pas joliment. Pour tout ce que vous lirez longuement, installez la collection Culmus, la famille de polices hébraïques libres faite précisément pour cela :

```bash
sudo apt-get install culmus
```

Vous obtenez David, Frank Ruehl, Miriam, Nachlieli et d'autres, couvrant les cas serif, sans serif et chasse fixe. Lancez ensuite `fc-cache -f` et choisissez-les dans l'application que vous utilisez. Frank Ruehl est celle qui ressemble à un livre imprimé.

## Le texte de droite à gauche dans les terminaux

Voici la partie vraiment gênante. Un terminal est une grille de cellules remplie de gauche à droite, et il ignore tout du texte bidirectionnel. L'hébreu sort inversé : les lettres sont justes mais l'ordre est à l'envers, et les lignes mêlant hébreu et anglais sont brouillées.

La solution est un filtre qui applique l'algorithme bidirectionnel d'Unicode à chaque ligne et émet les caractères dans l'ordre visuel, de sorte qu'un affichage naïf de gauche à droite les montre correctement. L'outil est `fribidi` :

```bash
sudo apt-get install fribidi
cat hebrew_file.txt | fribidi
```

Pour toute une session, vous pouvez envelopper ce que vous lisez souvent :

```bash
alias hcat='fribidi'
alias hless='fribidi | less'
```

C'est un truc d'affichage, pas une vraie solution. Si vous copiez du texte hors du terminal, il sera dans l'ordre visuel, donc faux. Pour éditer de l'hébreu, utilisez un éditeur qui comprend le bidi : Vim avec `set rightleft` pour les fichiers purement hébreux, Emacs et sa prise en charge du bidi, ou n'importe quel éditeur graphique, qui le font tous correctement. **Le terminal sert à regarder de l'hébreu ; écrivez ailleurs, dans un outil qui sait dans quel sens il va.**

## L'orthographe

Le correcteur orthographique hébreu est Hspell, un analyseur morphologique qui comprend réellement la langue au lieu de comparer à une liste de mots. Il se branche sur tout ce qui parle l'interface Hunspell :

```bash
sudo apt-get install hspell hunspell-he
```

Ensuite LibreOffice, Firefox et tout éditeur utilisant Enchant ou Hunspell peuvent vérifier l'hébreu. En ligne de commande, `hspell` prend lui-même un fichier et liste ce qu'il ne reconnaît pas, ce qui est utile dans les scripts.

## LibreOffice

Activez la disposition de texte complexe sous Outils, Options, Paramètres linguistiques, Langues : cochez la case CTL et définissez l'hébreu comme langue CTL. Cela débloque dans la barre d'outils les boutons de paragraphe de droite à gauche et permet de définir une police CTL distincte, où va votre choix de Culmus. Les documents Word envoyés par des hébréophones s'ouvrent alors avec leur direction intacte.

Une habitude à prendre : définissez la direction du paragraphe plutôt que de vous battre avec le curseur. Un paragraphe de droite à gauche gère correctement de lui-même les nombres et les mots anglais incrustés ; un paragraphe de gauche à droite où l'on tape de l'hébreu, non.

## Ce qui reste pénible

Le texte à directions mêlées dans les noms de fichiers et les commandes shell est désagréable, et je l'évite le plus souvent. Certaines applications affichent encore l'hébreu avec la mauvaise graisse de police ou ignorent la police CTL. Et l'algorithme bidi se trompe assez souvent sur les caractères neutres, la ponctuation et les parenthèses, pour qu'on apprenne à vérifier.

Rien de tout cela n'est une raison de ne pas travailler en hébreu sous Linux. C'est une raison de passer une heure à tout installer proprement, une fois pour toutes, plutôt que de se battre avec chaque pièce au fil des rencontres.

+++
date = 2013-09-08
description = "Les fichiers Word se déforment dans LibreOffice surtout à cause des polices manquantes. Installez des polices à métriques compatibles comme Carlito et Caladea, réglez les substitutions, et demandez un PDF pour regarder."
slug = "word-documents-in-libreoffice"
title = "Pourquoi les documents Word s'affichent mal dans LibreOffice, et ce qui aide vraiment"

[taxonomies]
tags = ["linux", "opinion"]
+++

Quelqu'un vous envoie un `.doc` ou un `.docx`, vous l'ouvrez dans LibreOffice, et il est de travers. Les lignes reviennent à un autre endroit, un saut de page a bougé, un tableau déborde, la police du titre n'est pas la police du titre. L'expéditeur dit que chez lui tout est bien, et il dit vrai. Voici ce qui se passe et ce que vous pouvez faire, à peu près dans l'ordre de l'efficacité.

## C'est surtout une affaire de polices

La cause de loin la plus importante n'est pas le format de fichier. C'est que le document réclame des polices que vous n'avez pas.

Un document Word venu d'une machine Windows utilise typiquement Times New Roman, Arial, Calibri ou Cambria. Si ces polices ne sont pas installées, LibreOffice en substitue une autre. Le substitut a des largeurs de lettres différentes, donc chaque ligne contient un nombre de caractères différent, donc chaque paragraphe a une hauteur différente, donc les sauts de page tombent ailleurs et le tableau qui tenait sur une page n'y tient plus. **La mise en page est une conséquence de la largeur des glyphes, et si les largeurs changent, tout ce qui en dépend change.**

Cela n'a rien à voir avec la compétence de LibreOffice. Word sur une machine privée des mêmes polices fait la même chose.

## Installer les polices à métriques compatibles

Le premier remède est d'obtenir des polices dont les glyphes ont les mêmes largeurs que celles qu'attend le document.

Pour les anciennes polices de Microsoft, il existe un paquet qui les télécharge depuis la distribution gratuite de Microsoft elle-même :

```bash
sudo apt-get install ttf-mscorefonts-installer
```

Il vous donne Arial, Times New Roman, Courier New, Verdana et quelques autres. Les documents écrits avant 2007 utilisent surtout celles-là et s'afficheront ensuite presque à l'identique.

Calibri et Cambria, les polices par défaut depuis Office 2007, ne sont pas distribuées librement. La réponse, ce sont Carlito et Caladea, deux polices de Google qui ne sont pas des copies de Calibri et de Cambria mais qui leur sont *compatibles en métriques* : chaque glyphe a exactement la même largeur. Les lettres ont un aspect un peu différent ; la mise en page ne bouge pas.

```bash
sudo apt-get install fonts-crosextra-carlito fonts-crosextra-caladea
```

LibreOffice sait substituer automatiquement Carlito à Calibri et Caladea à Cambria. Une fois ces deux paquets installés, la plupart des documents Word modernes cessent de se reformater. Rafraîchissez ensuite le cache des polices et redémarrez LibreOffice :

```bash
fc-cache -f
```

## Vérifier la table de substitution

Si un document utilise encore une police que vous n'avez pas, dites explicitement à LibreOffice par quoi la remplacer. Sous Outils, Options, LibreOffice, Polices, il y a une table de remplacement. Saisissez la police manquante à gauche et le substitut choisi à droite, et cochez Toujours. Choisissez le substitut selon les métriques, pas selon l'allure : Liberation Sans pour Arial, Liberation Serif pour Times New Roman, Liberation Mono pour Courier New, car elles ont aussi été conçues pour avoir les mêmes largeurs.

## Options de compatibilité

Les différences restantes tiennent à la façon dont les deux programmes composent le texte quand les polices concordent. LibreOffice possède une série d'interrupteurs de compatibilité sous Outils, Options, LibreOffice Writer, Compatibilité, et il en règle la plupart automatiquement quand il détecte un fichier Word. Deux méritent d'être connus si un document se comporte encore mal : l'option qui ajoute l'espacement des paragraphes et des tableaux en haut des pages, et celle qui utilise les métriques de l'imprimante pour la mise en forme du document. Basculez-les et surveillez le nombre de pages.

## Enregistrer sous quel format

Si le document retourne à un utilisateur de Word, réenregistrez-le dans le format d'origine, pas en ODF. Chaque conversion perd un peu, et un aller-retour entre deux formats perd deux fois. Méfiez-vous des fonctions qui supportent mal le voyage : les modifications suivies, la numérotation complexe, les zones de texte ancrées à des endroits bizarres, et tout ce qui touche aux champs.

## Quand renoncer

Certains documents ne s'arrangeront pas. Les brochures très travaillées, les formulaires faits de zones de texte flottantes, tout ce dont l'auteur a arraché la mise en page à Word à la main. Pour ceux-là, le geste honnête est de s'arrêter et de demander un PDF. Un PDF, c'est exactement ce que l'expéditeur a vu, et vous n'aviez presque jamais besoin de modifier la brochure de toute façon.

**Les formats de document servent à éditer ; le PDF sert à regarder.** L'essentiel de la frustration avec les documents Word sous Linux vient de ce qu'on emploie le premier quand on voulait le second.

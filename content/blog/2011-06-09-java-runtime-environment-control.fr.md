+++
date = 2011-06-09
description = "Quatre façons de définir des propriétés de la JVM à l'exécution : environnement, ligne de commande, code source et fichier JNLP, plus le réglage d'anticrénelage qui corrige les polices par défaut médiocres de Java."
slug = "java-runtime-environment-control"
title = "Contrôler l'environnement d'exécution de Java"

[taxonomies]
tags = ["java", "programmation", "linux"]
+++

Il existe quatre façons de contrôler l'environnement d'exécution de Java :

- La variable d'environnement _JAVA_OPTIONS.
- La ligne de commande qui lance la machine virtuelle Java.
- Le code source Java. Dans ce cas, il faut veiller à définir l'option avant que le sous-système auquel elle est destinée ne la lise.
- Avec Java Web Start, on peut aussi utiliser le fichier JNLP pour contrôler l'environnement transmis à la JVM qui s'exécute.

En voici des exemples :

- `export _JAVA_OPTIONS='-Dawt.useSystemAAFontSettings=lcd'`
- `java -Dawt.useSystemAAFontSettings=lcd [arguments...]`
- `System.setProperty("awt.useSystemAAFontSettings","lcd");`
- `property name="awt.useSystemAAFontSettings" value="lcd"` (sous l'élément `resources`)

Chacune de ces méthodes a naturellement ses avantages et ses inconvénients. Avec Java Web Start, il est difficile de contrôler les variables d'environnement ou la ligne de commande, mais deux options (le fichier JNLP et le code source lui-même) restent ouvertes.

Certaines propriétés, comme l'option d'anticrénelage, ont une valeur par défaut notoirement mauvaise, et la définir (comme ci-dessus) donne un bien meilleur rendu.

Les valeurs de la clé `awt.useSystemAAFontSettings` sont les suivantes :

- `false` correspond à la désactivation du lissage des polices sur le bureau.

- `on` correspond à « Meilleures formes / Meilleur contraste » de Gnome (pas d'équivalent sous Windows).

- `gasp` correspond au lissage des polices `Standard` de Windows (pas d'équivalent sur le bureau Gnome).

- `lcd` correspond au `lissage sous-pixel` de Gnome et à `ClearType` de Windows.

Quelle est la meilleure option ? Honnêtement, je n'en sais rien. Sur mon portable, `lcd` donne le meilleur résultat. Faites-moi part de votre propre expérience...

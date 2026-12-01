+++
date = 2010-06-26
description = "Gardez les fichiers de WordPress sous l'identité root, ne confiez les dossiers des extensions et des thèmes à l'utilisateur du serveur web que le temps d'une installation, puis reprenez-les."
slug = "wordpress-and-unix-security"
title = "WordPress et la sécurité UNIX"

[taxonomies]
tags = ["wordpress", "sécurité", "linux"]
+++

Voici ce que j'ai appris à mes dépens. Parfois, on voudrait que WordPress installe lui-même les extensions, les thèmes et le reste, sans passer par une connexion ssh ou ftp. Peut-être avez-vous votre propre machine et ne voulez-vous ni exécuter ni configurer un serveur ssh ou ftp (c'est mon cas). Vous avez alors le choix : installer les extensions et les thèmes à la main (il suffit de les décompresser dans $WORDPRESS/wp-content/[plugins|themes]), ou donner à WordPress les permissions nécessaires pour qu'il le fasse à votre place. L'inconvénient de la seconde solution est, bien sûr, la sécurité : quiconque pénètre dans votre serveur obtient un accès en écriture aux fichiers de WordPress eux-mêmes. Pour l'éviter, vous pouvez garder tous vos fichiers WordPress sous l'identité root.root (sécurité maximale) et ne modifier les permissions que le temps de l'installation de l'extension ou du thème.

Voici comment procéder pour une installation parfaitement sûre :

- Coupez l'accès du monde extérieur à votre serveur web, en abaissant votre lien réseau externe avec `ifdown eth0`. Cette étape ne vaut que si vous êtes maniaque de la sécurité.
- `chown -R [webuser].[webgroup] [wordpress]/wp-content/{plugins,themes}`. Remplacez webuser et webgroup par l'utilisateur et le groupe de votre serveur web. Sur les systèmes dérivés de Debian, c'est généralement www-data ; sinon, `ps -ef` vous le dira.
        - Installez maintenant vos extensions ou vos thèmes depuis la machine locale, ou depuis une machine distante si vous n'avez pas suivi l'étape de sécurité ci-dessus.
        - `chown -R root.root [wordpress]/wp-content/{plugins,themes}`. Cela referme le verrou de la sécurité.

Notez que certaines extensions WordPress bizarres écrivent dans le dossier web au cours de leur fonctionnement normal. Si vous en utilisez et que la sécurité vous inquiète, je vous exhorte à vous en débarrasser et à trouver des substituts. Si vous ne pouvez pas vous en passer, vous ne pourrez probablement appliquer aucune pratique de sécurité sensée à votre blogue.

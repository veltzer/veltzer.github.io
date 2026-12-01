+++
date = 2010-06-24
description = "Une seule ligne de commande dpkg purge tous les paquets restés à l'état rc, c'est-à-dire supprimés mais dont les fichiers de configuration sont toujours sur le système."
slug = "purging-unneeded-debian-packages"
title = "Purger les paquets inutiles sur un système Debian"

[taxonomies]
tags = ["linux", "debian"]
+++

Si vous voulez supprimer tous les paquets à l'état « rc » (ce qui signifie que le paquet a déjà été supprimé mais que seule sa configuration demeure), vous pouvez utiliser la commande suivante en tant qu'administrateur :

`dpkg --purge`dpkg --list | grep "^rc" | tr -s " " | cut -d " " -f 2``

Veillez à sauvegarder les fichiers de configuration dont vous avez besoin avant de la lancer.

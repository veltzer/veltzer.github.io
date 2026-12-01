+++
date = 2010-07-24
description = "atime transforme chaque lecture sur disque en écriture, l'un des pires réglages par défaut d'UNIX. Ajoutez noatime aux options de montage dans /etc/fstab pour un système plus rapide et un disque plus durable."
slug = "noatime-on-running-linux"
title = "Utiliser « noatime » sur un système Linux en fonctionnement"

[taxonomies]
tags = ["linux", "performance", "systèmes-de-fichiers"]
+++

Lors de la mise à niveau de mon système Ubuntu, mon `/etc/fstab` a été écrasé par le processus de mise à niveau. Il semble que le nouveau fichier `/etc/fstab` n'ait pas conservé mes anciennes préférences pour les systèmes de fichiers. Je ne l'ai pas remarqué pendant un moment, mais j'ai bien remarqué que mon système était poussif. Au bout d'un certain temps, je me suis rappelé que j'avais auparavant utilisé `noatime` comme option de montage pour tous mes disques durs, ce qui m'avait donné un peu plus de vitesse et ménagé mes disques.

Expliquons d'abord ce que signifie `noatime`. `atime`, ou Access Time (date d'accès), est un attribut que tous les systèmes de fichiers UNIX dignes de ce nom stockent pour chaque fichier. C'est l'une des 3 dates conservées : la date de modification des métadonnées, `ctime`, la date de dernière modification, `mtime`, et la date de dernier accès, `atime`. Des trois, atime est la plus controversée, car elle implique que chaque lecture sur le disque s'accompagne d'une opération d'écriture. C'est l'un des pires réglages par défaut de votre système UNIX.

La solution consiste simplement à désactiver atime. Attention : cela peut casser quelques applications bizarres qui s'appuient sur atime. Si vous voulez que votre système reste le plus « par défaut » possible, ne faites pas ce que je suggère. Si vous voulez de meilleures performances et une plus longue durée de vie de votre disque dur, et que vous ne craignez pas de vous séparer d'une ou deux applications inadaptées, cette astuce est pour vous.

Comment faire ? Modifiez simplement `/etc/fstab` et ajoutez `noatime` dans la 4e colonne, celle des options de montage, pour chaque système de fichiers dont vous voulez éviter la mise à jour de la date d'accès. Redémarrez votre système. Exécutez `mount(1)` pour vérifier que tous vos systèmes de fichiers sont correctement montés. Profitez-en.

Quelles applications cassent ? En fait, je n'ai encore vu aucune application casser à cause de ce changement. Je tourne avec « noatime » depuis 2 ans et toutes les applications semblent bien se comporter. Si vous connaissez une application qui casse, faites-le-moi savoir...

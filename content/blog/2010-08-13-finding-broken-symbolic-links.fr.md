+++
date = 2010-08-13
description = "find n'a pas de type pour les liens cassés, et find -L va trop loin. Lancer test -e depuis find sur chaque lien les trouve en conservant toutes les fonctions de find."
slug = "finding-broken-symbolic-links"
title = "Trouver les liens symboliques cassés"

[taxonomies]
tags = ["linux", "systèmes-de-fichiers", "ligne-de-commande"]
+++

J'ai parfois besoin de trouver tous les liens symboliques cassés d'un dossier, récursivement ou non. `find(1)` est l'outil UNIX par excellence pour chercher des fichiers, mais il n'offre pas d'option explicite `-and -type brokenlink`...

Certaines solutions consistent à envoyer la sortie de `find(1)` vers un autre outil. Elles sont sous-optimales : dès qu'on quitte le confort de `find(1)`, on renonce à beaucoup de ses fonctions et on se heurte à d'autres problèmes (les noms de fichiers contenant des espaces, pour n'en citer qu'un).

D'autres solutions consistent à faire `find -L . -type l`, ce qui force `find(1)` à suivre tous les liens symboliques et à n'afficher, au bout du compte, que ceux qu'il ne peut pas suivre. Cette solution a ses propres défauts. D'une part, on ne veut pas forcément que `find(1)` suive chaque lien symbolique, car il pourrait s'égarer dans de vastes zones du disque qu'on ne souhaite pas parcourir. D'autre part, il y a une différence entre un lien symbolique qu'on ne peut pas suivre et un lien qu'on ne peut pas lire.

Ma solution est la suivante :
`find . -type l -and -not -exec test -e {} \; -print`

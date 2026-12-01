+++
date = 2025-09-01
description = "Google-Chrome sous Linux vous espionne, consomme du CPU et use votre disque à force d'écritures. Passez à Firefox ; un script liste les configurations à changer quand vous migrez."
slug = "chrome-to-firefox"
title = "Passer de Google-Chrome à Firefox sous Linux"

[taxonomies]
tags = ["navigateur", "linux", "sécurité"]
+++

## Les problèmes de Google-Chrome

Google-Chrome pose plusieurs problèmes, certains propres à Linux, d'autres non.

* Google-Chrome vous espionne et envoie beaucoup trop d'informations à Google et aux annonceurs.
* Google-Chrome utilise beaucoup trop de CPU sous Linux et sa réactivité est bien pire que celle de Firefox. Je l'ai effectivement constaté sur des sites d'entraînement à la dactylographie.
* Google-Chrome écrit trop et use votre disque sous Linux. C'est un problème connu <https://unix.stackexchange.com/questions/438456/google-chrome-high-i-o-writes>

Le résultat de tout cela est que je recommande Firefox sous Linux plutôt que Google-Chrome.

J'ai écrit un script appelé `browser_move_to_firefox.sh` où l'on peut voir toutes les configurations à changer lorsqu'on passe à un autre navigateur.

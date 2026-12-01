+++
date = 2010-09-06
description = "Configurer sshd pour l'authentification par clé publique avec une phrase secrète sur la clé, afin qu'un portable ou un téléphone perdu n'ouvre pas la porte de votre ordinateur personnel."
slug = "ssh-pubkey-plus-password"
title = "Configurer le serveur ssh pour une authentification par clé publique + mot de passe"

[taxonomies]
tags = ["sécurité", "linux"]
+++

Dans mon effort pour sécuriser mon ordinateur personnel, j'ai de nouveau livré bataille au serveur ssh pour le configurer exactement « comme je le veux » (tm). Je préfère clé publique + mot de passe, car cela garantit que si je perds mon portable, mon téléphone ou autre, la personne qui le trouvera n'aura pas accès à mon ordinateur personnel.

Sans plus de cérémonie, voici les différentes étapes nécessaires.

**Configurer le serveur ssh**
Éditez `/etc/ssh/sshd_config` et utilisez les entrées suivantes :
Protocol 2 # protocol 1 is outdated
PubkeyAuthentication yes # I want public key to be used for authentication (and possibly to be combined with a pass phrase)

Et bien sûr, plusieurs protocoles d'authentification sont inutiles :
ChallengeResponseAuthentication no
KerberosAuthentication no
GSSAPIAuthentication no
PasswordAuthentication no
UsePAM no

**Créer les clés**
Toujours sur le serveur, dans le dossier personnel de l'utilisateur avec lequel vous voulez vous connecter à distance, créez la paire de clés privée/publique avec `ssh-keygen -t dsa` dans `~/.ssh` (l'emplacement par défaut de ssh-keygen). Vous obtenez deux fichiers : `id_dsa` (clé privée) et `id_dsa.pub` (clé publique).

J'ai utilisé des clés `dsa` dans cet article ; vous pouvez utiliser des clés `rsa` en passant `-t rsa` à `ssh-keygen`.

Dans le même dossier sur le serveur, créez un fichier nommé `authorized_keys` contenant la clé publique (ce peut être une simple copie de `id_dsa.pub`, mais il peut contenir de nombreuses clés, éventuellement une par utilisateur autorisé à se connecter à ce compte ou une par appareil nomade).

Lors de la création de la paire de clés, une phrase secrète vous est demandée. C'est là que vous choisissez si vous aurez besoin ou non d'une phrase secrète (qui joue le rôle de mot de passe) pour accéder à ce compte. Si vous laissez la phrase secrète vide, vous autorisez un accès par clé seule, sans mot de passe, ce qui est dangereux : quiconque met la main sur votre appareil nomade peut accéder à votre compte sans aucune information supplémentaire.

**Distribuer les clés**
Copiez la clé privée `~/.ssh/id_dsa` sur les appareils nomades depuis lesquels vous voulez accéder au serveur (portable, téléphone, etc.). Si l'appareil nomade est une machine Linux, placez la clé privée au même endroit (`~/.ssh/id_dsa`) dans le dossier personnel de l'utilisateur qui souhaite accéder au serveur. Si vous utilisez, pour accéder au serveur, un autre outil que ssh en ligne de commande sur une machine Linux, il doit disposer d'un emplacement où brancher la clé privée. S'il n'en a pas, jetez-le. Putty (un client ssh très répandu sous Windows) permet d'utiliser une clé privée pour se connecter.

**Remarque :**
En essayant tout cela, beaucoup de gens échouent parce qu'ils font toutes leurs expériences depuis un poste de bureau. Sur un bureau, un système appelé `ssh-agent` fait l'authentification à votre place pour vous éviter de taper plusieurs fois le même mot de passe. Cet agent pose problème pendant les expériences, car il faut le prévenir que vous avez changé de clés. Donc, chaque fois que vous changez de clés (que vous régénérez les fichiers `~/.ssh/{id_dsa,id_dsa.pub}`), vous devez lancer `ssh-add` pour l'en informer. Une autre option est de ne pas faire toutes les expériences depuis un bureau mais depuis un shell de connexion (`Ctrl+Alt+1` ou autre), de sorte que l'agent n'entre pas en jeu (c'est déjà assez compliqué sans lui). Ce n'est qu'une fois tout configuré que vous vous reconnectez au bureau graphique pour tout essayer.

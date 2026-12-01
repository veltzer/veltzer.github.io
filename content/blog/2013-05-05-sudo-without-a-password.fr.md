+++
date = 2013-05-05
description = "Comment supprimer le mot de passe de sudo avec un fichier dans sudoers.d, ou n'en exempter que quelques commandes, et le coût réel : tout processus qui tourne sous votre identité devient root."
slug = "sudo-without-a-password"
title = "Utiliser sudo sans mot de passe, et ce qu'on abandonne"

[taxonomies]
tags = ["linux", "administration-système", "sécurité"]
+++

Taper un mot de passe à chaque fois qu'on lance `sudo` est pénible. C'est aussi tout l'intérêt : le mot de passe est ce qui sépare un programme qui tourne sous votre identité d'un programme qui tourne en root. Si vous comprenez exactement ce que vous abandonnez et que vous voulez quand même l'abandonner, voici comment faire, et voici le bilan honnête de l'échange.

## Quand c'est raisonnable

Il existe un cas réel. Un portable monoutilisateur, au disque entièrement chiffré, devant lequel vous seul vous asseyez, où la connexion exigeait déjà un mot de passe et où l'écran se verrouille quand vous partez. Sur une telle machine, un attaquant capable d'exécuter des commandes sous votre identité est déjà assis devant votre session déverrouillée, et l'invite de `sudo` est un ralentisseur plutôt qu'un mur.

Il existe aussi un mauvais cas qui ressemble au bon : une machine partagée, un serveur, tout ce qui est joignable depuis le réseau, ou toute machine où vous lancez parfois un logiciel que vous n'avez ni écrit ni lu. Passez à la dernière section avant de décider.

## La mise en place

D'abord, confirmez que vous appartenez au groupe `sudo`, celui auquel Debian et Ubuntu accordent les droits d'administration :

```bash
groups
```

Si `sudo` n'est pas dans la liste, ajoutez-vous, puis déconnectez-vous et reconnectez-vous ; l'appartenance aux groupes est lue à la connexion :

```bash
sudo adduser mark sudo
```

Créez maintenant un fichier dans `/etc/sudoers.d/`. N'éditez pas `/etc/sudoers` lui-même ; le répertoire de fichiers additionnels existe pour que les mises à jour de paquets et vos modifications ne se disputent jamais, et pour qu'un seul mauvais fichier ne puisse pas enfermer tout le monde dehors. Utilisez `visudo`, qui vérifie la syntaxe avant d'enregistrer, car une erreur de syntaxe dans un fichier sudoers peut vous laisser sans aucun `sudo` fonctionnel :

```bash
sudo visudo -f /etc/sudoers.d/nopasswd
```

Mettez-y ceci :

```text
# Allow members of group sudo to run any command without a password
%sudo ALL=(ALL) NOPASSWD: ALL
```

Enregistrez. `visudo` fixe correctement les permissions, mais si vous avez créé le fichier autrement, corrigez-les ; `sudo` refuse de lire un fichier sudoers lisible par tous :

```bash
sudo chmod 0440 /etc/sudoers.d/nopasswd
```

La prochaine commande `sudo` ne demandera plus rien. Si elle demande encore, vérifiez que le nom du fichier ne contient pas de point ; les fichiers de `sudoers.d` dont le nom contient un `.` ou se termine par `~` sont ignorés, volontairement, pour que les copies de sauvegarde des éditeurs ne deviennent jamais une politique.

## Une version plus étroite

Inutile d'aller jusqu'au bout. L'irritant le plus courant est une poignée de commandes que vous lancez de nombreuses fois par jour, et vous pouvez n'exempter que celles-là :

```text
%sudo ALL=(ALL) NOPASSWD: /usr/bin/apt-get, /usr/bin/systemctl, /bin/mount, /bin/umount
```

Tout le reste demande encore le mot de passe. Cela conserve l'essentiel du confort pour une exposition bien moindre, et c'est ce que je recommanderais à quiconque hésite devant la version complète.

## Ce que vous avez réellement abandonné

Soyons précis. Avant le changement, un code exécuté avec vos privilèges pouvait lire et effacer vos fichiers, envoyer du courrier en votre nom et installer n'importe quoi dans votre répertoire personnel, mais il ne pouvait pas toucher au système sans votre mot de passe. Après le changement, **tout processus qui tourne sous votre identité est root quand il le veut.** Une faille de navigateur, un `make install` malveillant, un script copié depuis une page web, un `pip install` du mauvais paquet : chacun possède désormais la machine, pas seulement votre compte.

L'autre chose abandonnée est la pause. L'invite du mot de passe est le dernier moment où l'on regarde la commande et où l'on se demande si c'est bien ce qu'on voulait. Un `sudo rm -rf` avec une faute de frappe dans le chemin, ce n'est pas la même expérience avec et sans cette pause.

Voilà tout l'échange. Le confort d'un côté, la distance entre votre compte et root de l'autre. Sur mon propre portable, je l'ai fait, avec la liste étroite plutôt que la règle générale. Sur tout ce que d'autres peuvent atteindre, je ne l'ai pas fait, et je ne le ferais pas.

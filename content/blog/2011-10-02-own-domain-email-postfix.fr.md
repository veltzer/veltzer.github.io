+++
date = 2011-10-02
description = "Le côté réception du courrier de votre propre domaine : Postfix qui livre à un vrai utilisateur, des alias pour les comptes de rôle, SpamAssassin, et les destinataires inconnus rejetés pendant le dialogue SMTP."
slug = "own-domain-email-postfix"
title = "Le courrier de votre propre domaine avec Postfix"

[taxonomies]
tags = ["linux", "administration-système", "auto-hébergement"]
+++

Gérer le courrier de son propre domaine est moins mystérieux qu'il n'y paraît, pourvu qu'on garde un objectif modeste : recevoir le courrier adressé à votre domaine, le livrer à un vrai utilisateur local, et rejeter tout ce qui est destiné à des gens qui n'existent pas. C'est la configuration que j'utilise, avec Postfix comme serveur de courrier et SpamAssassin pour le filtrage. Je ne traiterai pas ici la réputation d'envoi, DKIM et SPF, qui sont un sujet à part ; ceci est le côté réception.

## Installation

```bash
sudo apt-get install postfix spamassassin spamass-milter
```

Quand l'installeur de Postfix le demande, choisissez « Site Internet » et donnez-lui votre domaine.

## Le cœur de main.cf

Tout le comportement se trouve dans `/etc/postfix/main.cf`. Les lignes qui comptent :

```text
myhostname = mail.example.com
mydomain = example.com
myorigin = $mydomain
mydestination = $myhostname, $mydomain, localhost

# Deliver to local Unix users.
local_recipient_maps = proxy:unix:passwd.byname $alias_maps

# Reject mail for unknown users at the door, not after accepting it.
smtpd_recipient_restrictions =
    permit_mynetworks,
    reject_unauth_destination,
    reject_unknown_recipient_domain
```

La décision importante est ce dernier bloc. **Rejetez le courrier destiné à des utilisateurs inexistants pendant le dialogue SMTP, avant de l'avoir accepté.** Si vous acceptez d'abord et découvrez ensuite que l'utilisateur n'existe pas, vous êtes obligé soit d'envoyer un rebond (ce qui, pour un pourriel à l'expéditeur falsifié, revient à spammer un tiers innocent), soit de le jeter en silence (ce qui perd du vrai courrier envoyé avec une faute de frappe). Rejeter d'emblée oblige le serveur expéditeur à gérer sa propre erreur.

## Alias : une vraie boîte derrière plusieurs noms

Vous ne voulez pas un compte Unix pour chaque adresse. Vous voulez que les adresses de rôle standard atterrissent dans votre propre boîte. C'est à cela que sert `/etc/aliases` :

```text
root:       mark
postmaster: mark
webmaster:  mark
abuse:      mark
hostmaster: mark
mark:       mark
```

Chaque message adressé à `root@`, `postmaster@`, `webmaster@` et aux autres est dirigé vers le véritable utilisateur administratif, qui n'est pas root. Après avoir modifié le fichier, il faut le compiler dans la base que Postfix lit réellement :

```bash
sudo newaliases
```

Oublier `newaliases` est l'erreur classique : vous modifiez `/etc/aliases`, rien ne change, parce que Postfix lit `/etc/aliases.db`, que `newaliases` régénère. La convention des RFC exige que `postmaster` et `abuse` fonctionnent sur tout domaine qui envoie du courrier ; réglez donc ces deux-là même si vous ne réglez rien d'autre.

## SpamAssassin

`spamass-milter` remet chaque message entrant à SpamAssassin avant la livraison. Activez-le dans `/etc/default/spamassassin` et pointez Postfix vers le milter dans `main.cf` :

```text
smtpd_milters = unix:/var/spool/postfix/spamass/spamass.sock
```

SpamAssassin note chaque message et l'étiquette ou le rejette au-delà d'un seuil que vous fixez. Laissez-le apprendre de votre propre courrier avec `sa-learn` et il s'améliore.

## Le tester

```bash
echo "test" | mail -s "hello" mark@example.com
sudo tail -f /var/log/mail.log
```

Surveillez le journal pendant que le message arrive, est noté, puis est livré. Envoyez ensuite à une adresse qui n'existe pas et vérifiez qu'elle est rejetée à l'étape SMTP plutôt qu'acceptée puis renvoyée en rebond.

Voilà toute la configuration de réception : un domaine qui accepte le courrier de ses vrais utilisateurs, dirige les comptes de rôle vers vous, et renvoie à la porte les erreurs des inconnus au lieu de les accueillir puis de nettoyer après coup.

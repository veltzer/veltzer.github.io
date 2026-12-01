+++
date = 2014-05-20
description = "Les mots de passe enregistrés de Firefox et de Chrome s'affichent depuis un shell en quelques secondes. Ils sont à l'abri d'un disque volé, pas de ce qui tourne sous votre identité : mettez un mot de passe principal et verrouillez l'écran."
slug = "browser-passwords-command-line"
title = "Lire les mots de passe enregistrés de son navigateur en ligne de commande"

[taxonomies]
tags = ["linux", "sécurité", "ligne-de-commande"]
+++

Tous les navigateurs proposent de retenir vos mots de passe, et la plupart des gens acceptent. Il vaut la peine de savoir exactement où vont ces mots de passe et le peu de chose qui les sépare de quiconque peut exécuter une commande sous votre identité. Cet article montre comment lire les mots de passe enregistrés de Firefox et de Chrome depuis un shell sous Linux. L'intérêt est en partie pratique, car un script qui les lit est un bon moyen de migrer d'un navigateur à l'autre ou d'auditer ce que vous avez enregistré, et en partie un avertissement.

## Où Firefox les garde

Firefox stocke les identifiants dans votre répertoire de profil, sous `~/.mozilla/firefox/<profile>/`. Deux fichiers comptent :

- `logins.json` contient le site, le nom d'utilisateur et le mot de passe, les deux derniers étant chiffrés.
- `key4.db` (profils plus anciens : `key3.db`) est une base SQLite contenant la clé qui les déchiffre.

Le chiffrement est réel, mais la clé se trouve à côté des données. Sauf si vous définissez un mot de passe principal, la clé elle-même est protégée par un mot de passe vide, ce qui veut dire que tout le dispositif relève de l'obscurcissement plutôt que de la protection.

Le moyen le plus propre de les lire est le script `firefox_decrypt`, un petit programme Python qui lit les deux fichiers et utilise la bibliothèque NSS que Firefox livre lui-même :

```bash
git clone https://github.com/unode/firefox_decrypt.git
cd firefox_decrypt
python firefox_decrypt.py
```

Il liste vos profils, demande le mot de passe principal si vous en avez un, et affiche chaque identifiant enregistré. Pour obtenir une sortie exploitable par une machine en vue d'une migration :

```bash
python firefox_decrypt.py --format csv > ~/firefox-logins.csv
```

Si vous préférez voir les pièces brutes, la moitié en clair n'est que du JSON :

```bash
python -m json.tool ~/.mozilla/firefox/*.default/logins.json | grep -E 'hostname|encryptedUsername'
```

## Où Chrome les garde

Chrome stocke les identifiants dans une base SQLite :

```text
~/.config/google-chrome/Default/Login Data
```

Les noms d'utilisateur et les URL sont en clair. Les mots de passe sont chiffrés avec une clé que Chrome confie au trousseau du bureau via libsecret ; sur un bureau GNOME ou KDE, la clé vit donc dans votre trousseau et est déverrouillée à l'ouverture de session. Copiez d'abord la base, car Chrome la garde verrouillée pendant qu'il tourne :

```bash
cp ~/.config/google-chrome/Default/Login\ Data /tmp/login-data.db
sqlite3 /tmp/login-data.db 'select origin_url, username_value from logins;'
```

Pour obtenir aussi les mots de passe, il vous faut l'entrée du trousseau. Avec les outils `libsecret` installés :

```bash
secret-tool lookup application chrome
```

affiche la clé que Chrome utilise. Déchiffrer chaque `password_value` avec elle demande quelques lignes de Python avec `pycryptodome` (AES en mode CBC, un sel fixe et un nombre d'itérations fixe, documentés dans le code source de Chrome lui-même) ; plusieurs petits scripts sur le web font exactement cela, et n'importe lequel fonctionnera. Si Chrome a été lancé avec `--password-store=basic`, il n'y a aucun trousseau et les mots de passe sont stockés sous une forme que n'importe quel script peut ouvrir directement.

## Ce que cela vous apprend

Relisez les deux sections et notez ce qu'elles ont en commun. **Les mots de passe sont protégés contre un inconnu qui vole le disque, et contre personne qui peut exécuter une commande sous votre identité.** Tout programme que vous lancez, tout script qu'un site vous fait exécuter par ruse, tout collègue qui s'assoit à votre bureau déverrouillé peut tout afficher en une seconde.

Trois conséquences :

- Définissez un mot de passe principal dans Firefox si la machine reste parfois sans surveillance et déverrouillée. C'est la seule chose qui transforme l'obscurcissement en chiffrement.
- Verrouillez l'écran. C'est toute la défense de Chrome sur un bureau en marche.
- Considérez le magasin de mots de passe enregistrés comme une commodité offrant la même sécurité qu'un fichier texte dans votre répertoire personnel, car c'est ce qu'il est. Un vrai gestionnaire de mots de passe, avec sa propre phrase secrète et sa base verrouillée au repos, est d'une autre catégorie.

Les commandes ci-dessus sont les mêmes que celles d'un attaquant. Les connaître est la raison de prendre ces trois points au sérieux.

+++
date = 2010-07-03
description = "Mode d'emploi pas à pas pour signer ses commits et ses tags git avec une clé GPG : générer la paire de clés avec gpg2, indiquer son adresse électronique à git, puis valider ou étiqueter avec -s."
slug = "git-and-signing"
title = "Git et la signature"

[taxonomies]
tags = ["git", "sécurité"]
+++

J'utilise désormais git intensivement pour la gestion de configuration et je voulais signer mes objets. Je n'ai trouvé aucun guide complet sur le sujet ; voici donc la liste d'instructions à laquelle j'ai fini par arriver :

- Si vous avez déjà une clé dont vous vous servez pour signer des choses (courrier, code, peu importe), vous pouvez passer directement au point 4. Sinon, choisissez un nom, une adresse électronique et une phrase secrète que vous utiliserez pour signer votre code.
- Créez une paire de clés à partir du nom, de l'adresse et de la phrase secrète choisis. Vous pouvez le faire avec `gpg2 --gen-key`. Le programme est interactif et très facile à utiliser. Il est fourni avec le paquet `gnupg2` sur Ubuntu ou Debian. Les clés sont générées dans `~/.gnupg`. Pour vérifier que tout s'est bien passé, vous pouvez lister toutes les clés avec `gpg2 --list-public-keys`.
- Configurez git pour qu'il utilise votre adresse électronique. Cela revient généralement à modifier votre fichier de configuration git, `~/.gitconfig`, et à y renseigner l'option `email` de la section `user` avec votre adresse.
- Signez votre modification quand vous la validez ou l'étiquetez. Pour un commit, utilisez « git -s commit ». Pour un tag, utilisez « git tag -s -m 'commit message' [tagname] ».

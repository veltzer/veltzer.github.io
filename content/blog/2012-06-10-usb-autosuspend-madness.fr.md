+++
date = 2012-06-10
description = "Une souris qui traîne sous Ubuntu 12.04 n'est pas un matériel défaillant mais laptop-mode-tools qui la met en veille. Une ligne dans sa configuration de suspension USB y met fin pour de bon."
slug = "usb-autosuspend-madness"
title = "La suspension automatique USB est la raison pour laquelle votre souris s'endort"

[taxonomies]
tags = ["linux", "ubuntu", "matériel"]
+++

Voici un symptôme qui vous fera douter de votre matériel. Vous cessez de bouger la souris quelques secondes, vous la rebougez, et pendant un instant il ne se passe rien. Puis le pointeur saute pour rattraper son retard. Parfois un clavier fait pareil : la première frappe après une pause est avalée. Vous soupçonnerez la souris, le câble, le port USB, le noyau. Ce n'est aucun d'eux.

**C'est une fonction d'économie d'énergie qui fait exactement ce qu'on lui a dit, à un périphérique qu'elle aurait dû laisser tranquille.**

Ceci a été écrit pour Ubuntu 12.04, où le coupable est un paquet nommé `laptop-mode-tools`. D'autres distributions et d'autres années ont le même mécanisme sous d'autres noms, et le diagnostic se transpose.

## Ce qui se passe

Le noyau Linux peut placer un périphérique USB inactif dans un état de basse consommation, et le réveiller quand on en a de nouveau besoin. Cela s'appelle la suspension automatique USB. Pour une webcam ou une imprimante, c'est inoffensif et cela économise un peu de batterie. Pour un périphérique de saisie, c'est un désastre, car ce qui réveille le périphérique est précisément l'entrée que vous essayiez de lui donner, et le réveil prend assez de temps pour se remarquer.

Le noyau a ici une valeur par défaut raisonnable. C'est `laptop-mode-tools` qui la supplante au nom de l'autonomie, et il le fait pour tous les périphériques USB qu'il trouve, sauf si vous lui dites le contraire. Si vous avez installé le paquet volontairement, vous savez qu'il est là. Sinon, vérifiez quand même, car il vient avec certaines configurations de portables et vous pouvez l'avoir sans l'avoir jamais demandé :

```bash
dpkg -l laptop-mode-tools
```

S'il est installé, c'est presque certainement votre problème.

## La solution

Le paquet garde sa politique USB dans un seul fichier :

```text
/etc/laptop-mode/conf.d/usb-autosuspend.conf
```

Ouvrez-le en root et trouvez la ligne qui décide si l'outil gère ou non la suspension automatique USB. Elle est livrée ainsi :

```bash
CONTROL_USB_AUTOSUSPEND="auto"
```

Changez-la en :

```bash
CONTROL_USB_AUTOSUSPEND="0"
```

Cela dit au paquet de ne plus toucher du tout à la gestion d'énergie USB et de laisser en place les valeurs par défaut du noyau. Redémarrez ensuite le service pour que le changement prenne effet :

```bash
sudo /etc/init.d/laptop-mode restart
```

Bougez la souris. Le retard a disparu, et il reste disparu après les redémarrages, car le fichier de configuration est ce que le service lit à chaque démarrage.

## L'alternative plus douce

Si vous voulez garder la suspension automatique pour tout sauf vos périphériques de saisie, le même fichier a une liste noire. Trouvez les identifiants de fabricant et de produit des périphériques fautifs :

```bash
lsusb
```

Chaque ligne se termine par un `ID` de la forme `046d:c52b`. Ajoutez ceux que vous voulez protéger à la variable de liste noire du même fichier de configuration, séparés par des espaces :

```bash
AUTOSUSPEND_USBID_BLACKLIST="046d:c52b 04f2:0402"
```

et redémarrez le service comme ci-dessus. Je ne m'en donne pas la peine. L'économie de batterie obtenue en suspendant une souris est négligeable, et le coût de la fonction qui se déclenche mal sur un périphérique que je n'ai pas encore mis en liste noire, c'est un nouvel après-midi comme celui qui a produit ce billet.

## Pourquoi je note cela

Pas parce que la solution est difficile. Parce que le symptôme est si trompeur. Rien dans une souris poussive ne dit gestion d'énergie. Cela dit matériel cassé, et les gens remplacent du matériel pour si peu.

**Une fonction invisible quand elle marche et qui ressemble à une panne matérielle quand elle ne marche pas est une fonction mal conçue**, quelles que soient ses bonnes intentions. La bonne valeur par défaut pour tout ce que l'humain touche directement est de ne jamais dormir. Le paquet s'est trompé là-dessus, et tant que ce n'est pas corrigé en amont, les deux lignes ci-dessus sont le contournement.

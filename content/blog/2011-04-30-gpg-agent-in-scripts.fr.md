+++
date = 2011-04-30
description = "Les scripts lancés sous sudo ou ssh perdent votre gpg-agent et redemandent sans cesse la phrase secrète. Transmettez-leur GPG_AGENT_INFO et le cache de l'agent fait le travail."
slug = "gpg-agent-in-scripts"
title = "Utiliser gpg-agent pour écrire des scripts qui s'authentifient"

[taxonomies]
tags = ["sécurité", "linux"]
+++

Il arrive que vous vouliez écrire un script shell, ou autre, et que ce script doive s'exécuter sous `sudo`.
Dans ces conditions, si le script fait quoi que ce soit qui exige une authentification, il ne se comportera
pas comme prévu. En clair, la fenêtre habituelle d'authentification n'apparaîtra pas. L'outil est peut-être
écrit de façon à traiter le problème et à se rabattre sur d'autres méthodes d'authentification, mais il se
peut aussi qu'il ne le fasse pas. Dans tous les cas, ce que vous voulez vraiment, c'est que votre propre agent
d'authentification (le petit programme appelé `gpg-agent`, qui tourne sur presque toutes les distributions
Linux depuis votre connexion jusqu'à votre déconnexion) fasse l'authentification. Cela vous épargne beaucoup
de clics. Imaginez que le script doive faire X fois quelque chose qui exige une authentification. Si le script
n'utilise pas d'agent, il ne pourra pas mettre les phrases secrètes en cache et vous devrez retaper la phrase
secrète plusieurs fois. Il se peut aussi que votre agent d'authentification ait déjà votre phrase secrète dans
son cache, et vous pouvez ainsi vous éviter de la taper une fois de plus.

Bien. Alors comment faire ? Eh bien, dans votre environnement d'origine, vous avez une variable appelée `GPG_AGENT_INFO`. Cette variable contient les détails de la façon de se connecter à votre agent d'authentification. Si vous lancez des scripts ordinaires, cette variable, qui est une variable d'environnement, leur est automatiquement disponible. Mais si vous lancez vos scripts via `ssh` ou `sudo`, ce n'est pas le cas. Il suffit de rendre la variable disponible à ces scripts. Évidemment, les utilisateurs sous lesquels ces scripts s'exécuteront devront avoir le bon niveau de permission pour parler à votre agent gpg. Comment la rendre disponible ? Une façon est de passer cette variable en ligne de commande et de la transformer en variable d'environnement dès le démarrage du script.

+++
date = 2008-05-18
description = "Cessons de demander si Microsoft a changé. Demandons plutôt lesquelles de cinq exigences vérifiables elle a satisfaites : formats ouverts, protocoles documentés, non-agression en matière de brevets, aucune exclusivité OEM, tests ouverts."
slug = "demands-on-microsoft"
title = "Ce que le logiciel libre devrait exiger de Microsoft"

[taxonomies]
tags = ["logiciel-libre", "windows", "opinion"]
+++

Tous les quelques mois, Microsoft annonce une nouvelle initiative d'ouverture, et tous les quelques mois le monde du logiciel libre se demande s'il doit y croire. Je pense que le débat est mal posé. La question n'est pas de savoir si Microsoft est sincère ; une entreprise n'est pas le genre d'entité qui est sincère ou insincère. La question est de savoir ce qui, concrètement, devrait être vrai pour que l'interopérabilité soit réelle, et si ces choses-là sont effectivement livrées.

Voici ma liste. Chaque point est vérifiable, et chacun compte pour une raison que j'exposerai.

## Des formats de documents ouverts

Les formats dans lesquels sont stockés les documents du monde entier doivent être entièrement spécifiés, librement implémentables et ne pas dépendre d'un seul éditeur. Un format que seul un produit sait lire correctement est un verrou posé sur chaque fichier écrit dans ce format.

Cela compte parce que les documents survivent aux logiciels. Une lettre écrite aujourd'hui devrait rester lisible dans trente ans sans la licence de personne. La situation actuelle, où les formats bureautiques dominants sont spécifiés après coup, sur des milliers de pages, avec un comportement qui revient à dire *faites ce que fait notre produit*, ne passe pas la barre. Une spécification que personne d'autre que son auteur ne peut implémenter n'est pas une spécification.

## Des protocoles documentés

Chaque protocole que le système d'exploitation et ses produits serveur parlent sur le réseau doit être documenté assez bien pour qu'une implémentation indépendante puisse être écrite à partir du seul document, sans rétro-ingénierie et sans contrat de licence.

Partage de fichiers, authentification, services d'annuaire, courrier. Ce sont les routes d'un réseau. Quand un seul éditeur détient la seule carte exacte, le produit de tout autre éditeur est un citoyen de seconde zone par construction, et non parce qu'il serait moins bon. Le projet Samba a passé des années à rétro-concevoir ce qui aurait dû être un document public, et la Commission européenne a dû contraindre à la divulgation. Une divulgation sous contrainte n'est pas de l'ouverture.

## La non-agression en matière de brevets

Une promesse, juridiquement contraignante et irrévocable, de ne faire valoir aucun brevet contre les implémentations des formats et protocoles ci-dessus, y compris celles distribuées sous licence libre.

Sans cela, tous les autres points de la liste sont un piège. Un format documenté qui enfreint un brevet dès l'instant où on l'implémente a été documenté pour vous attirer, non pour vous laisser sortir. Les déclarations vagues sur le fait de ne pas poursuivre les implémentations *non commerciales* n'aident en rien, parce que les licences libres qui comptent ne font pas cette distinction et ne le peuvent pas.

## Aucune exclusivité OEM

Les fabricants de matériel doivent être libres de livrer des machines avec un autre système d'exploitation, ou sans aucun, sans perdre les conditions dont ils bénéficient pour les machines livrées avec Windows.

C'est le point que l'on oublie, parce qu'il n'est pas technique. Mais c'est lui qui décide si une alternative peut atteindre un utilisateur qui n'a pas déjà décidé d'aller la chercher. Une taxe sur chaque machine vendue, payée que l'acheteur ait voulu le logiciel ou non, c'est ainsi qu'un monopole se finance, et aucune ouverture des formats ne la compense.

## Des tests d'interopérabilité menés au grand jour

Des suites de tests publiques, et des résultats publics, montrant que des implémentations indépendantes des formats et protocoles fonctionnent réellement face aux propres produits de Microsoft.

Un document qui dit *voici le protocole* est une affirmation. Un test qu'un serveur tiers réussit face à un client Windows est une preuve. Une ouverture qui ne peut pas être testée est un communiqué de presse.

## Pourquoi une liste plutôt que la confiance

Je n'ai délibérément rien écrit ici sur les intentions. Il se peut fort bien que Microsoft compte des gens qui veulent tout cela ; les grandes entreprises comptent des gens qui veulent tout. Ce que fait l'entreprise est déterminé par ses intérêts, et son intérêt est de garder le verrou tout en donnant l'impression de l'ôter.

**Le monde du logiciel libre devrait donc cesser de demander si Microsoft a changé et commencer à demander lesquels des points de la liste ont été livrés.** Cette question a une réponse à tout moment, elle ne dépend de la sincérité de personne et aucune annonce ne peut y satisfaire.

Si les cinq sont livrés, la plateforme cesse d'être un verrou et devient un produit qui rivalise sur ses mérites, ce qui est tout ce que quiconque a jamais demandé. D'ici là, la bonne réponse à la prochaine initiative d'ouverture est de brandir la liste et de demander quelle ligne elle raye.

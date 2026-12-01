+++
date = 2026-09-12
description = "Un réseau maillé de téléphones aux identités cryptographiques auto-générées n'exige aucune invention nouvelle. Ce qui l'empêche, ce sont les fréquences concédées aux opérateurs et le besoin d'écoute de l'État."
slug = "a-decentralized-cellular-network"
title = "Un réseau cellulaire que personne ne possède est techniquement facile et politiquement interdit"

[taxonomies]
tags = ["technologie", "politique"]
+++

Chaque téléphone que vous avez en poche est une radio. Chacun peut parler à tous les autres dans un rayon de quelques centaines de mètres. Il y en a des milliards, densément regroupés là où se trouvent les gens. Et pourtant, pour envoyer un message à la personne qui se tient à côté de vous, le message monte vers une antenne appartenant à une entreprise, traverse le réseau cœur de cette entreprise, redescend vers l'antenne, et vous payez l'entreprise pour ce privilège.

Je veux esquisser le fonctionnement d'un réseau sans l'entreprise, puis dire pourquoi il n'existe pas, car la raison n'est pas celle qu'on suppose.

## L'esquisse technique

Un réseau cellulaire décentralisé comporte trois couches, et aucune ne demande d'invention.

**La couche radio.** Les téléphones parlent directement aux téléphones voisins, et à de petites cellules fixes que les gens posent sur leurs rebords de fenêtre et leurs toits, sur un spectre que chacun peut utiliser sans licence. Ce spectre existe ; c'est celui sur lequel fonctionnent déjà le réseau sans fil et le Bluetooth, et il y en a davantage à des fréquences plus élevées. La portée par saut est courte, mais les sauts sont bon marché et les nœuds sont partout. C'est un maillage, et des maillages ont été construits maintes fois, des réseaux communautaires couvrant des villes entières aux systèmes d'urgence qui fonctionnent quand les antennes sont tombées.

**La couche de routage.** Un message trouve son chemin à travers de nombreux sauts sans aucun annuaire central, comme le routage d'Internet était conçu pour le faire à l'origine avant de se recentraliser. Les nœuds apprennent qui sont leurs voisins, échangent ce qu'ils savent et transmettent les paquets vers la destination. Là où le maillage est ténu, un nœud doté d'une connexion filaire fait le pont vers l'Internet ordinaire. Les protocoles pour cela ont des décennies.

**La couche d'identité.** Personne ne vous attribue un numéro. Votre identité est une clé cryptographique que vous générez vous-même, et l'on vous joint par elle. Les messages sont chiffrés de bout en bout par défaut, car il n'y a pas d'opérateur à qui se fier et donc aucune raison de rien laisser en clair. Cela aussi existe et fonctionne aujourd'hui dans plusieurs systèmes de messagerie.

Assemblez les trois et vous avez téléphonie, messagerie et données entre tous ceux qui sont à portée les uns des autres, sans coût marginal, sans opérateur, sans base d'abonnés, sans point central où écouter ou à partir duquel tout couper.

## Qui paie

L'objection évidente est que les réseaux coûtent de l'argent. Antennes, liaisons de collecte, ingénieurs. Qui paie pour un réseau sans propriétaire ?

Pour l'essentiel, personne n'a à le faire. Les radios sont déjà achetées ; elles sont dans les téléphones. Les cellules fixes sont du matériel grand public bon marché que les gens achètent pour la même raison qu'ils achètent un routeur sans fil. La partie coûteuse d'un réseau conventionnel, le cœur et la collecte, disparaît en grande partie quand le trafic reste local, et la plupart du trafic est local.

Là où un coût subsiste, pour les passerelles vers l'Internet au sens large et pour les nœuds qui portent plus que leur part, le problème du règlement est exactement celui que j'ai décrit dans [la façon dont la cryptomonnaie permet à une organisation décentralisée de gérer l'argent](@/blog/2024-10-11-crypto-funds-decentralized-organizations.md). Un nœud qui transmet vos paquets peut être payé une fraction de centime pour cela, automatiquement, par le protocole, sans entreprise au milieu. Le mécanisme pour payer de petites sommes à des inconnus sans intermédiaire était la pièce qui manquait depuis des décennies et qui ne manque plus.

## Pourquoi il n'existe pas

La technologie est donc disponible, le matériel est déployé et le problème du paiement a une solution. Pourquoi payez-vous un opérateur ?

**Parce que le spectre qui fonctionne bien est concédé sous licence, et que les licences ont été vendues aux opérateurs.** Les fréquences qui portent loin et traversent les murs, celles qui font un bon réseau et pas seulement un réseau possible, sont attribuées par l'État à une poignée d'entreprises pour des sommes énormes. Les utiliser sans licence est un délit. Les bandes libres sont les restes : courte portée, encombrées, et délibérément maintenues ainsi.

On présente cela comme de la physique. Le spectre est rare, les interférences sont réelles, quelqu'un doit coordonner. Tout cela est vrai, et tout cela est hors sujet. La coordination n'exige pas la propriété, et certainement pas la propriété par trois entreprises. Le maillage se coordonne lui-même ; c'est à cela que servent les protocoles. Le régime de licences a été conçu pour un monde de quelques émetteurs de forte puissance et il a été conservé, bien après la fin de ce monde, parce qu'il rapporte des recettes à l'État et des rentes de monopole aux titulaires.

Ajoutez le second obstacle : le besoin du régulateur de pouvoir écouter. Un réseau sans opérateur n'a personne à qui signifier un mandat, aucune base de données à réquisitionner, aucun interrupteur à actionner. Tout État trouve cela intolérable, et tout État a fait en sorte que les téléphones vendus sur son territoire ne fassent pas ce que leurs radios pourraient faire.

**Le réseau que personne ne possède est interdit non parce qu'il échouerait mais parce qu'il fonctionnerait**, et son bon fonctionnement supprimerait d'un coup une source de recettes, une rente et un point de contrôle. Cela fait trois groupes puissants contre et un public diffus pour, ce qui est la configuration où le public perd à chaque fois.

## Ce qui changerait la donne

Pas un meilleur protocole. Les protocoles sont très bien.

Une décision, prise par le public plutôt que par les titulaires et le régulateur, selon laquelle le spectre est un bien commun et les téléphones que les gens achètent seront autorisés à l'utiliser. C'est un acte politique, pas d'ingénierie, et c'est le genre d'acte qu'un système représentatif trouve presque impossible, car les parties intéressées sont concentrées, bien financées et dans la pièce, tandis que les bénéficiaires sont tout le monde, ce qui dans ce système veut dire personne.

J'écris cela non parce que j'espère voir le réseau bâti bientôt, mais parce qu'il est utile de savoir précisément où se situe l'obstacle. Il n'est pas dans la radio. Il est dans la question de savoir à qui l'on a permis de posséder l'air.

+++
date = 2012-01-22
description = "Table unique, table par classe, table par classe concrète et INHERITS de PostgreSQL, comparées sur les contraintes, les requêtes, les index et ce que fait le mappeur, avec une règle pour choisir."
slug = "database-inheritance"
title = "L'héritage en base de données : trois façons de le faire et ce que chacune coûte"

[taxonomies]
tags = ["programmation", "bases-de-données"]
+++

Les modèles objet ont l'héritage, les bases de données relationnelles non, et toute application qui projette l'un sur l'autre doit décider comment. Il y a trois réponses classiques, plus une que PostgreSQL offre nativement, et le choix a des conséquences sur les contraintes, les requêtes, les index et le mappeur objet-relationnel qui viendra se placer par-dessus. Je veux les exposer clairement, parce que la décision se prend d'ordinaire par défaut et se regrette un an plus tard.

Prenons l'exemple habituel. Un `Vehicle` a un `id`, un `owner` et un `registration`. Un `Car` ajoute `doors` ; un `Truck` ajoute `payload_kg`.

## L'héritage à table unique

Une seule table contient tout, avec une colonne qui dit de quel type est la ligne :

```sql
CREATE TABLE vehicle (
    id            SERIAL PRIMARY KEY,
    kind          TEXT NOT NULL CHECK (kind IN ('car', 'truck')),
    owner         TEXT NOT NULL,
    registration  TEXT NOT NULL UNIQUE,
    doors         INTEGER,
    payload_kg    INTEGER
);
```

**Les requêtes sont triviales.** Chaque véhicule est une ligne d'une table ; « tous les véhicules appartenant à X » est un seul parcours et « tous les camions » un filtre sur `kind`. Le chargement polymorphe n'a besoin d'aucune jointure.

**Les contraintes sont faibles.** `doors` doit être `NULL` pour un camion et `NOT NULL` pour une voiture, et le schéma ne peut pas le dire sans une contrainte de vérification par colonne de sous-classe :

```sql
CHECK ((kind = 'car') = (doors IS NOT NULL)),
CHECK ((kind = 'truck') = (payload_kg IS NOT NULL))
```

Cela marche pour deux sous-classes. Pour vingt, avec dix colonnes chacune, la table est surtout faite de `NULL` et les contraintes forment un mur de texte. L'espace gaspillé est rarement le problème ; ce qui se perd, c'est le schéma comme documentation.

**Les index sont partagés.** Un index sur `payload_kg` indexe aussi tous les `NULL` des voitures. Les index partiels (`WHERE kind = 'truck'`) y remédient là où la base les gère.

C'est le favori du mappeur, parce que c'est le plus facile à implémenter, et c'est le bon choix quand les sous-classes ne diffèrent que de quelques colonnes et que l'on interroge sans cesse à travers la hiérarchie.

## L'héritage à table par classe

Une table par classe, les tables des sous-classes ne contenant que leurs propres colonnes et une clé étrangère vers la ligne parente :

```sql
CREATE TABLE vehicle (
    id            SERIAL PRIMARY KEY,
    owner         TEXT NOT NULL,
    registration  TEXT NOT NULL UNIQUE
);

CREATE TABLE car (
    id     INTEGER PRIMARY KEY REFERENCES vehicle(id) ON DELETE CASCADE,
    doors  INTEGER NOT NULL
);

CREATE TABLE truck (
    id          INTEGER PRIMARY KEY REFERENCES vehicle(id) ON DELETE CASCADE,
    payload_kg  INTEGER NOT NULL
);
```

**Les contraintes sont exactes.** Chaque colonne est `NOT NULL` là où elle doit l'être, le schéma se lit comme le diagramme de classes, et une clé étrangère vers `vehicle(id)` signifie « n'importe quel véhicule » tandis qu'une vers `car(id)` signifie « une voiture ». C'est la réponse normalisée, celle qu'un spécialiste des bases de données dessinera au tableau.

**Les requêtes demandent des jointures.** Charger une voiture, c'est `vehicle JOIN car`. Charger « tous les véhicules avec leurs données de sous-classe », c'est un `LEFT JOIN` vers chaque table de sous-classe, ou une requête par sous-classe et une fusion dans l'application. Insérer une voiture, ce sont deux insertions dans une transaction. Rien de tout cela n'est difficile ; tout cela représente plus de travail par ligne que la table unique, et le mappeur vous le cachera jusqu'au jour où vous regarderez le journal des requêtes.

**Une chose que le schéma ne sait pas dire :** qu'une ligne de `vehicle` a exactement une ligne de sous-classe, ni zéro ni deux. On peut l'imposer avec un déclencheur, ou en mettant une colonne `kind` sur `vehicle` et une colonne correspondante sur chaque sous-classe avec une clé étrangère composite. La plupart des gens ne s'en donnent pas la peine, et la plupart finissent par trouver une ligne orpheline.

## L'héritage à table par classe concrète

Une table par classe concrète, chacune portant toutes les colonnes héritées, et aucune table parente :

```sql
CREATE TABLE car (
    id            SERIAL PRIMARY KEY,
    owner         TEXT NOT NULL,
    registration  TEXT NOT NULL UNIQUE,
    doors         INTEGER NOT NULL
);

CREATE TABLE truck (
    id            SERIAL PRIMARY KEY,
    owner         TEXT NOT NULL,
    registration  TEXT NOT NULL UNIQUE,
    payload_kg    INTEGER NOT NULL
);
```

**Chaque table est autonome**, ce qui est rapide pour les requêtes à l'intérieur d'une classe et agréable pour une classe qui n'est presque jamais traitée comme son parent.

**Le parent disparaît.** Il n'y a pas de table `vehicle`, donc rien à quoi une autre table puisse faire référence quand elle veut dire « n'importe quel véhicule ». Le `UNIQUE` sur `registration` vaut par table : une voiture et un camion peuvent donc partager une immatriculation, et y remédier demande un déclencheur ou une table externe. « Tous les véhicules » est un `UNION ALL` sur chaque table de sous-classe, et ajouter une sous-classe oblige à modifier toutes ces requêtes. Les deux séquences `SERIAL` distribuent aussi des identifiants qui se recoupent, de sorte que `id` seul n'identifie plus un véhicule ; il faut `(kind, id)`, sur quoi le mappeur aura son mot à dire.

Utilisez-la quand les classes partagent une interface dans le code mais sont véritablement des choses distinctes dans les données. C'est le mauvais choix dès que quelque chose doit pointer vers le parent.

## La version native de PostgreSQL

PostgreSQL a l'héritage de tables intégré :

```sql
CREATE TABLE vehicle (
    id            SERIAL PRIMARY KEY,
    owner         TEXT NOT NULL,
    registration  TEXT NOT NULL UNIQUE
);

CREATE TABLE car (doors INTEGER NOT NULL) INHERITS (vehicle);
CREATE TABLE truck (payload_kg INTEGER NOT NULL) INHERITS (vehicle);
```

Un `SELECT * FROM vehicle` renvoie aussi les lignes de `car` et de `truck`, avec les colonnes du parent, et `SELECT * FROM ONLY vehicle` ne renvoie que les lignes insérées directement dans le parent. Le stockage est à table par classe concrète (chaque enfant contient ses propres lignes complètes) ; l'interrogation est à table unique (le parent voit tout). Cela ressemble au meilleur des deux mondes.

Le piège est ce qui ne s'hérite pas. **Les contraintes d'unicité, les clés primaires et les clés étrangères s'appliquent table par table.** Le `UNIQUE (registration)` sur `vehicle` n'empêche pas une voiture et un camion de partager une immatriculation, et une clé étrangère `REFERENCES vehicle(id)` depuis une autre table n'acceptera pas l'identifiant d'une voiture, parce que la ligne de la voiture n'est pas dans l'index de `vehicle`. Les contraintes de vérification et `NOT NULL` s'héritent ; les index non, et doivent être créés sur chaque enfant. C'est documenté, et c'est la raison pour laquelle la fonctionnalité sert bien plus au partitionnement qu'à la modélisation.

## Ce que le mappeur vous fera

Tout mappeur objet-relationnel gère les deux premières stratégies et la plupart gèrent la troisième ; Hibernate les appelle `SINGLE_TABLE`, `JOINED` et `TABLE_PER_CLASS`. Deux avertissements tirés de l'expérience.

Le choix par défaut du mappeur est presque toujours la table unique, parce que c'est le plus facile pour le mappeur. Ce n'est pas la même chose que d'être adapté à vos données.

Et le mappeur générera les requêtes polymorphes à votre place, ce qui veut dire que vous ne verrez le `LEFT JOIN` vers douze tables de sous-classes que lorsqu'il sera lent. Décidez de la stratégie en regardant les requêtes que vous exécuterez réellement, écrivez-en deux à la main pour chaque disposition, et choisissez avec le plan d'exécution sous les yeux.

## La règle que j'utilise

Table unique quand les sous-classes diffèrent peu et que les requêtes à travers la hiérarchie dominent. Table par classe quand le schéma doit être juste et que les jointures sont abordables, ce qui est le cas le plus souvent. Table par classe concrète quand les classes ne partagent que du code. `INHERITS` de PostgreSQL pour les partitions, et pour la modélisation seulement après avoir lu deux fois le paragraphe sur ce qui ne s'hérite pas.

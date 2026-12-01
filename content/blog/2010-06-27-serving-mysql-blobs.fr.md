+++
date = 2010-06-27
description = "Comment servir correctement un fichier stocké dans un BLOB MySQL avec PHP, et pourquoi on ne devrait généralement pas le faire : gardez les octets sur le disque et seulement les métadonnées dans la base."
slug = "serving-mysql-blobs"
title = "Servir un fichier depuis un blob MySQL, et pourquoi il vaut probablement mieux s'en abstenir"

[taxonomies]
tags = ["php", "mysql", "programmation"]
+++

Tôt ou tard, une application web doit stocker des fichiers : images téléversées par les utilisateurs, PDF, pièces jointes. Ils peuvent aller à deux endroits, le système de fichiers ou la base de données, et c'est vers la base que l'on se tourne quand on veut tout au même endroit, sauvegardé par une seule commande, protégé par un seul jeu de permissions. MySQL a pour cela un type `BLOB`. Voici comment servir correctement un fichier qui s'y trouve, puis un plaidoyer pour ne pas le faire.

## La table

```sql
CREATE TABLE files (
    id        INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
    name      VARCHAR(255) NOT NULL,
    mime      VARCHAR(127) NOT NULL,
    size      INT UNSIGNED NOT NULL,
    modified  DATETIME NOT NULL,
    data      LONGBLOB NOT NULL
);
```

Stockez le type MIME et la taille à côté des octets. On peut les calculer au moment de servir le fichier, mais c'est du gaspillage, et la taille est nécessaire pour un en-tête avant même que les données soient lues. `LONGBLOB` contient jusqu'à quatre gigaoctets ; `BLOB` seul s'arrête à 64 kilooctets, ce qui est la première mauvaise surprise de tout le monde.

## Le script

```php
<?php
$id = isset($_GET['id']) ? (int) $_GET['id'] : 0;
if ($id <= 0) {
    header('HTTP/1.1 404 Not Found');
    exit;
}

$db = new PDO('mysql:host=localhost;dbname=site;charset=utf8', 'user', 'password');
$db->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);

$stmt = $db->prepare('SELECT name, mime, size, modified, data FROM files WHERE id = ?');
$stmt->execute(array($id));
$row = $stmt->fetch(PDO::FETCH_ASSOC);
if (!$row) {
    header('HTTP/1.1 404 Not Found');
    exit;
}

$etag     = '"' . md5($id . $row['modified'] . $row['size']) . '"';
$modified = gmdate('D, d M Y H:i:s', strtotime($row['modified'])) . ' GMT';

if ((isset($_SERVER['HTTP_IF_NONE_MATCH']) && $_SERVER['HTTP_IF_NONE_MATCH'] === $etag) ||
    (isset($_SERVER['HTTP_IF_MODIFIED_SINCE']) && $_SERVER['HTTP_IF_MODIFIED_SINCE'] === $modified)) {
    header('HTTP/1.1 304 Not Modified');
    exit;
}

header('Content-Type: ' . $row['mime']);
header('Content-Length: ' . $row['size']);
header('Content-Disposition: inline; filename="' . addslashes($row['name']) . '"');
header('Last-Modified: ' . $modified);
header('ETag: ' . $etag);
header('Cache-Control: public, max-age=86400');
echo $row['data'];
```

Quatre points de ce script comptent, et on les oublie régulièrement.

**Convertissez l'identifiant.** `(int)` transforme tout ce que la chaîne de requête contient d'hostile en nombre. La requête préparée vous protégerait de toute façon, mais une demande avec `id=abc` doit donner un 404, pas une requête SQL.

**Envoyez le vrai type de contenu.** Sans lui, le navigateur devine, et sa supposition pour un PDF est tantôt une boîte de dialogue de téléchargement, tantôt un écran de caractères illisibles. Le type a été enregistré au téléversement : servez-vous-en.

**Envoyez la longueur.** Les navigateurs n'affichent une progression et ne réutilisent la connexion que s'ils savent ce qui arrive. La taille est dans la table ; aucune raison de les faire attendre la fermeture de la connexion.

**Gérez les requêtes conditionnelles.** Les fichiers sont ce qu'un site sert de plus facilement mis en cache. Émettre `Last-Modified` et `ETag`, et répondre à une requête répétée par un `304`, fait que la deuxième consultation coûte une seule petite requête, au lieu de sortir de nouveau tout le blob de la base.

Remarquez aussi ce qui ne figure pas dans le script : pas de `ob_start()`, aucune sortie avant les en-têtes, et pas de balise fermante `?>`, qui risquerait d'envoyer un retour à la ligne après les octets.

## Pourquoi le système de fichiers est généralement préférable

Voici maintenant le réquisitoire. Tout ce qui précède fonctionne, et je l'ai fait tourner en production. Ce n'en est pas moins, dans la plupart des cas, la mauvaise conception.

Un fichier dans la base traverse la mémoire de la base, le protocole réseau, la mémoire de PHP et le serveur web avant d'atteindre le client. Un fichier sur disque est confié au noyau par `sendfile()`, par un serveur web optimisé depuis dix ans précisément pour cela, et PHP n'est jamais invoqué. Pour tout ce qui dépasse une vignette, la différence ne se compte pas en pourcents : c'est la différence entre un site qui sert des images et un site dont la base de données est occupée à servir des images.

Les sauvegardes empirent au lieu de s'améliorer. Un dump de base qui inclut des gigaoctets de blobs est d'autant plus long à produire, à transférer et à restaurer, et la restauration des petites données importantes doit désormais traîner avec elle les grosses données sans importance. La réplication transporte chaque octet de chaque téléversement vers chaque réplique.

Et les outils d'exploitation ne s'y prêtent pas. On ne peut pas faire un `ls` sur une colonne blob, ni un `rsync`, ni confier un répertoire à un CDN.

Le bon modèle est celui auquel tous les grands systèmes ont fini par aboutir : **stocker les octets sur le disque sous un nom dérivé de l'enregistrement, et ne stocker que les métadonnées dans la base.** La table ci-dessus perd sa colonne `data` et gagne une colonne `path`. Le script ci-dessus devient une vérification de permission suivie de `X-Sendfile` ou d'une redirection. Tout le reste, en-têtes de cache compris, demeure inchangé.

Gardez l'approche par blob pour les cas qu'elle sert réellement : des fichiers minuscules, des fichiers qui doivent être transactionnels avec la ligne à laquelle ils appartiennent, ou un déploiement où vous avez vraiment un seul processus et pas de système de fichiers digne de ce nom. Sinon, la base sert aux données sur les fichiers, et le disque aux fichiers.

+++
date = 2011-04-03
description = "La réécriture fourre-tout de WordPress transforme chaque URL égarée d'un site mixte en requête WordPress. Limitez ses règles à /blog/ et laissez le .htaccess racine gérer le reste."
slug = "htaccess-beyond-wordpress"
title = "WordPress veut posséder tout votre site, et votre .htaccess devrait dire non"

[taxonomies]
tags = ["wordpress", "administration-système", "auto-hébergement"]
+++

Le `.htaccess` que WordPress écrit pour lui-même suppose qu'il est la seule chose présente sur le domaine. Toute requête qui ne correspond à aucun fichier existant est remise à `index.php`, et WordPress décide de ce qu'elle signifie. Si votre site est aussi une galerie de photos, quelques pages statiques, deux ou trois scripts écrits par vous et un blog, cette hypothèse est fausse, et les symptômes sont étranges : une faute de frappe dans une URL de votre galerie produit une page « introuvable » de WordPress dans le thème du blog, et un répertoire que vous vouliez protéger répond par un article de blog. Voici le fichier que j'utilise à la place, bloc par bloc.

## La disposition qu'il suppose

```text
/var/www/site/            document root
    .htaccess             this file
    index.html            the front page, static
    gallery/              a photo gallery, its own application
    scripts/              my own PHP scripts
    blog/                 WordPress, installed in a subdirectory
    blog/.htaccess        WordPress's own file, left alone
```

Le but de cette disposition est que WordPress vive dans `blog/` et que ses règles vivent dans `blog/.htaccess`, où elles ne peuvent affecter que les URL sous `/blog/`. Le fichier racine gère tout le reste.

## Le fichier racine

```apache
# Nothing in this file mentions WordPress. That is deliberate.

Options -Indexes
ServerSignature Off

# Deny access to files that should never be served.
<FilesMatch "^(\.htaccess|\.htpasswd|\.git.*|.*\.(bak|old|sql|log))$">
    Order allow,deny
    Deny from all
</FilesMatch>

# The blog moved from the root to /blog/ in 2010; keep the old links alive.
RewriteEngine On
RewriteRule ^([0-9]{4})/([0-9]{2})/(.*)$ /blog/$1/$2/$3 [R=301,L]
RewriteRule ^feed/?$ /blog/feed/ [R=301,L]

# Protect the scripts directory with a password.
<IfModule mod_auth.c>
</IfModule>

# Sensible defaults for static content.
<IfModule mod_expires.c>
    ExpiresActive On
    ExpiresByType image/jpeg "access plus 1 month"
    ExpiresByType image/png "access plus 1 month"
    ExpiresByType text/css "access plus 1 week"
</IfModule>

AddDefaultCharset UTF-8
```

## Bloc par bloc

**Pas de listage des répertoires, pas de bannière de version.** `Options -Indexes` empêche Apache d'afficher le contenu de tout répertoire dépourvu de fichier d'index, ce qui, sur un site mixte, concerne la plupart d'entre eux. `ServerSignature Off` retire la version d'Apache des pages d'erreur. Aucun des deux n'a rien à voir avec WordPress, et c'est bien le but : ils s'appliquent à tout le site, donc leur place est à la racine.

**Les fichiers qui ne doivent jamais être servis.** Les éditeurs laissent derrière eux des fichiers `.bak`, des sauvegardes de base de données traînent dans la racine web, et un répertoire `.git` à la racine d'un site est une copie complète des sources et de leur historique pour quiconque la demande. Le bloc `FilesMatch` les refuse tous où qu'ils soient. Le fichier propre à WordPress ne le fait pas pour les répertoires extérieurs à `blog/`, parce qu'il ne sait pas qu'ils existent.

**Redirections des anciennes URL.** Quand le blog était à la racine, ses articles vivaient à `/2009/07/some-title/`. Ces liens se trouvent dans les pages d'autres gens et dans les moteurs de recherche, et une URL qui a fonctionné doit continuer à fonctionner. Les deux règles de réécriture envoient les anciennes formes vers leur nouvelle demeure sous `/blog/` avec une redirection permanente. C'est le seul endroit où le fichier racine sait que le blog existe, et il sait seulement où il a déménagé.

**Le répertoire des scripts.** Le bloc `mod_auth` vide est un emplacement réservé : la vraie protection par mot de passe se trouve dans `scripts/.htaccess`, où ont leur place un `Require valid-user` et un `AuthUserFile` situé hors de la racine web. Je garde ici cette ébauche pour que quiconque lit le fichier racine voie que le répertoire est protégé quelque part.

**Cache et jeu de caractères.** Une longue expiration pour les images, une semaine pour les feuilles de style, et un jeu de caractères par défaut pour qu'un fichier texte contenant de l'hébreu ne s'affiche pas en charabia. Là encore, c'est valable pour tout le site, donc à la racine.

## Ce qui manque, volontairement

Il n'y a pas ici de `RewriteRule . /index.php`. C'est cette ligne qui fait de WordPress le propriétaire de toute URL inconnue, et elle reste dans `blog/.htaccess`, où WordPress l'a écrite et où elle n'attrape que les URL sous `/blog/`. Une URL de galerie mal orthographiée reçoit maintenant le 404 d'Apache lui-même, comme il se doit, et une requête vers `/scripts/` reçoit une demande de mot de passe au lieu d'un article de blog.

Il n'y a rien non plus qui touche aux réglages de PHP. Ceux-ci sont propres à chaque application et ont leur place à côté d'elle ; relever la limite d'envoi pour le blog est [un exercice à part](@/blog/2011-02-20-increasing-wordpress-upload-size.md), avec son propre fichier.

## Pourquoi cela compte au-delà de la propreté

Une règle de réécriture qui attrape tout est une décision de sécurité autant que de routage. Toute requête à laquelle vos autres applications ne répondent pas devient une requête à laquelle WordPress répond, avec la surface d'attaque de WordPress, exécutant le code de WordPress, dans un répertoire que vous avez peut-être sécurisé en supposant que seules les URL du blog y parvenaient. Limiter les règles au sous-répertoire fait que l'exposition de chaque application est celle de ses propres URL, et rien de plus. J'ai écrit sur [le verrouillage du répertoire WordPress lui-même](@/blog/2010-06-26-wordpress-and-unix-security.md) ; ceci est la couche extérieure de la même idée.

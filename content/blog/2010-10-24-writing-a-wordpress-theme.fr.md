+++
date = 2010-10-24
description = "Le thème WordPress minimal est un style.css et un index.php qui exécute la boucle. Construisez-en un de zéro et tous les gros thèmes deviennent lisibles."
slug = "writing-a-wordpress-theme"
title = "Un thème WordPress, c'est deux fichiers et une boucle"

[taxonomies]
tags = ["wordpress", "php", "programmation"]
+++

Les thèmes que l'on télécharge sont volumineux parce qu'ils cherchent à ressembler à tout à la fois. Le minimum que WordPress accepte comme thème tient en deux fichiers, et comprendre ces deux-là rend lisible n'importe quel gros thème. Voici un thème construit de zéro, avec l'idée unique sur laquelle tout le reste d'un thème repose.

## Les deux fichiers obligatoires

Créez `wp-content/themes/bare/` et placez-y un `style.css` qui commence par un bloc de commentaire. Comme pour les plugins, c'est le commentaire que WordPress lit ; le reste du fichier est du CSS ordinaire :

```css
/*
Theme Name: Bare
Description: The smallest theme that works.
Author: Mark Veltzer
Version: 0.1
License: GPL2
*/

body { max-width: 40em; margin: 2em auto; font-family: serif; }
```

Le second fichier est `index.php`, qui sert de solution de repli pour toutes les pages que le site peut afficher. Avec ces deux seuls fichiers, le thème apparaît sous Apparence et peut être activé.

## La boucle

Tout ce que fait un thème tourne autour d'une seule construction. Avant l'exécution de votre gabarit, WordPress a déjà déterminé quels articles correspondent à cette requête : un seul article, une page, les dix derniers, ceux d'une étiquette, ceux d'un mois. Votre travail consiste à les parcourir. Ce parcours s'appelle la boucle, et la voici :

```php
<?php get_header(); ?>

<?php if (have_posts()) : ?>
    <?php while (have_posts()) : the_post(); ?>
        <article>
            <h2><a href="<?php the_permalink(); ?>"><?php the_title(); ?></a></h2>
            <p><?php the_time('Y-m-d'); ?></p>
            <?php the_content(); ?>
        </article>
    <?php endwhile; ?>
<?php else : ?>
    <p>Nothing here.</p>
<?php endif; ?>

<?php get_footer(); ?>
```

`have_posts()` demande s'il en reste, `the_post()` charge le suivant, et toute fonction commençant par `the_` affiche quelque chose sur l'article actuellement chargé. C'est tout le modèle. Un thème qui affiche un article seul et un thème qui affiche une archive exécutent la même boucle ; seuls diffèrent les articles que WordPress lui a remis.

## En-tête et pied de page

`get_header()` inclut `header.php` et `get_footer()` inclut `footer.php`. Les garder séparés permet à tous les gabarits de les partager :

```php
<!DOCTYPE html>
<html <?php language_attributes(); ?>>
<head>
    <meta charset="<?php bloginfo('charset'); ?>">
    <title><?php wp_title('|', true, 'right'); bloginfo('name'); ?></title>
    <link rel="stylesheet" href="<?php bloginfo('stylesheet_url'); ?>">
    <?php wp_head(); ?>
</head>
<body>
<h1><a href="<?php echo home_url(); ?>"><?php bloginfo('name'); ?></a></h1>
```

et le pied de page :

```php
<?php wp_footer(); ?>
</body>
</html>
```

`wp_head()` et `wp_footer()` ne sont pas de la décoration. Les plugins s'accrochent à ces moments pour insérer leurs scripts et leurs feuilles de style : un thème qui les omet casse la moitié des plugins du site.

## La hiérarchie des gabarits

Vous avez maintenant un thème, qui affiche tout avec `index.php`. Pour traiter certaines requêtes différemment, ajoutez un fichier portant le bon nom et WordPress le préférera automatiquement à `index.php` :

- `single.php` pour un article seul, `page.php` pour une page statique
- `archive.php` pour les archives par date, catégorie et étiquette ; `category.php` et `tag.php` quand vous voulez les séparer
- `home.php` pour la liste de la page d'accueil, `front-page.php` quand la page d'accueil est une page statique
- `search.php` et `404.php` pour ce que leur nom indique

Chacun contient la même boucle. La hiérarchie est une convention de nommage, pas un modèle de programmation, et vous pouvez ajouter des fichiers un par un selon vos besoins.

## functions.php

Si le répertoire du thème contient un `functions.php`, WordPress le charge avant toute autre chose, et il se comporte exactement comme un plugin fourni avec le thème. Servez-vous-en pour activer des fonctions et pour charger correctement les feuilles de style :

```php
<?php
function bare_setup() {
    add_theme_support('post-thumbnails');
    add_theme_support('automatic-feed-links');
    register_nav_menu('main', 'Main menu');
}
add_action('after_setup_theme', 'bare_setup');

function bare_styles() {
    wp_enqueue_style('bare', get_stylesheet_uri());
}
add_action('wp_enqueue_scripts', 'bare_styles');
```

Une fois la feuille de style mise en file de cette façon, vous pouvez supprimer la ligne `<link>` de `header.php` ; `wp_head()` l'affiche. Tout ce qui change le comportement plutôt que l'apparence relève d'un plugin et non de ce fichier, car les fonctions d'un thème disparaissent dès qu'on change de thème.

## D'où vient la taille

Un thème commercial, c'est ce squelette plus une page de réglages, une douzaine de fichiers de gabarit, des zones de widgets et énormément de CSS. Rien de cela ne change le modèle : WordPress choisit les articles, la hiérarchie des gabarits choisit le fichier, le fichier exécute la boucle, et les fonctions `the_` affichent. Lisez n'importe quel thème avec cela en tête et il cesse d'être intimidant.

Servez tout le répertoire en lecture seule pour le serveur web, comme tout ce qui se trouve sous `wp-content` ; j'en ai expliqué la raison dans [un article précédent](@/blog/2010-07-09-wordpress-unix-security-2.md).

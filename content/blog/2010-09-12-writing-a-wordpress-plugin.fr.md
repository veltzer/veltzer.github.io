+++
date = 2010-09-12
description = "Un plugin WordPress est un fichier PHP avec un commentaire d'en-tête et des fonctions accrochées à des actions et des filtres. Construit ici à partir de rien, avec les bonnes habitudes dès la première ligne."
slug = "writing-a-wordpress-plugin"
title = "Un plugin WordPress, c'est un fichier et deux fonctions"

[taxonomies]
tags = ["wordpress", "php", "programmation"]
+++

Les gens ont peur d'écrire des plugins WordPress parce que ceux qu'ils voient dans le répertoire font des milliers de lignes. Le mécanisme sous-jacent est minuscule. Un plugin est un fichier PHP avec un commentaire en tête, et tout ce qu'il fait consiste à demander à WordPress d'appeler vos fonctions à des moments nommés. Voici l'ensemble, construit à partir de rien.

## L'en-tête

Créez un répertoire `wp-content/plugins/hello-tags/` et, dedans, un fichier `hello-tags.php`. WordPress reconnaît un plugin au bloc de commentaire en tête de ce fichier, et à rien d'autre :

```php
<?php
/*
Plugin Name: Hello Tags
Description: Shows how little a plugin needs.
Version: 0.1
Author: Mark Veltzer
License: GPL2
*/

if (!defined('ABSPATH')) {
    exit;
}
```

Enregistrez-le : il apparaît déjà dans la rubrique Extensions de l'écran d'administration, prêt à être activé. Il ne fait encore rien. Le test sur `ABSPATH` empêche le fichier de rien faire si quelqu'un le demande directement depuis le web plutôt que par WordPress.

## Les actions : faire quelque chose à un moment donné

Pour construire une page, WordPress parcourt une longue séquence de moments nommés, et `add_action` accroche votre fonction à l'un d'eux. Pour ajouter une ligne au pied de chaque page :

```php
function hello_tags_footer() {
    echo '<p class="hello-tags">Rendered by Hello Tags.</p>';
}
add_action('wp_footer', 'hello_tags_footer');
```

Le premier argument est le nom du moment, le second est votre fonction. `wp_footer` se déclenche là où le thème appelle `wp_footer()`, ce que fait tout thème décent juste avant `</body>`. Parmi les autres moments que vous utiliserez constamment : `init` (WordPress est chargé, rien n'est encore affiché), `wp_enqueue_scripts` (l'endroit où ajouter feuilles de style et scripts), `admin_menu` (ajouter une page de réglages).

## Les filtres : modifier quelque chose au passage

`add_filter` repose sur la même idée, sauf que votre fonction reçoit une valeur, la modifie et doit la renvoyer. Pour ajouter les étiquettes de l'article à la fin du corps de chaque article :

```php
function hello_tags_append($content) {
    if (!is_single()) {
        return $content;
    }
    $tags = get_the_tag_list('<p>Tags: ', ', ', '</p>');
    return $content . $tags;
}
add_filter('the_content', 'hello_tags_append');
```

Oublier de renvoyer (`return`) la valeur est le bug classique des filtres : le corps de l'article disparaît en silence. Les filtres que vous rencontrerez le plus souvent sont `the_content`, `the_title`, `the_excerpt` et `wp_title`.

## Un shortcode

Un shortcode est un filtre au visage plus aimable. Il permet à un auteur de taper `[hello_tags]` dans un article et de le faire remplacer par votre fonction :

```php
function hello_tags_shortcode($atts) {
    $atts = shortcode_atts(array('prefix' => 'Tags: '), $atts);
    return get_the_tag_list('<span>' . esc_html($atts['prefix']), ', ', '</span>');
}
add_shortcode('hello_tags', 'hello_tags_shortcode');
```

`shortcode_atts` fusionne ce que l'auteur a saisi, par exemple `[hello_tags prefix="Filed under: "]`, avec vos valeurs par défaut. Échappez toujours ce qui provient d'un humain avant de l'afficher ; `esc_html` est le minimum.

## Activation et désactivation

Si votre plugin a besoin de préparer quelque chose une seule fois, enregistrez un crochet d'activation. Ici, il stocke une option par défaut ; à la désactivation, il la supprime :

```php
function hello_tags_activate() {
    add_option('hello_tags_enabled', 1);
}
register_activation_hook(__FILE__, 'hello_tags_activate');

function hello_tags_deactivate() {
    delete_option('hello_tags_enabled');
}
register_deactivation_hook(__FILE__, 'hello_tags_deactivate');
```

La table des options est l'endroit où vivent les réglages des plugins. `get_option('hello_tags_enabled')` les relit n'importe où.

## Les bonnes habitudes dès la première ligne

- **Préfixez chaque nom de fonction et d'option.** Tous les plugins du site partagent un même espace de noms PHP. Deux plugins qui définissent tous deux `footer()` font tomber tout le site avec une erreur fatale.
- **Dans un filtre, ne jamais afficher, toujours renvoyer.** Afficher depuis un filtre place le texte en haut de la page au lieu de l'endroit voulu.
- **Échappez à la sortie.** `esc_html`, `esc_attr`, `esc_url`. WordPress ne le fait pas pour vous.
- **Gardez le fichier en lecture seule pour le serveur web.** Un plugin que le serveur web peut modifier est un plugin qu'un attaquant peut réécrire. J'ai écrit sur [ce que cela donne en pratique](@/blog/2010-06-26-wordpress-and-unix-security.md).

Voilà le mécanisme complet. Tous les gros plugins que vous avez installés répètent ce schéma : un en-tête, des fonctions accrochées à des moments, des valeurs modifiées au passage. Leur taille vient du fait qu'ils font beaucoup de choses, pas du fait que l'une d'elles serait difficile.

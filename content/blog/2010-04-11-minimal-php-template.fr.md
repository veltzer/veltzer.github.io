+++
date = 2010-04-11
description = "PHP est déjà un langage de gabarits. Dix lignes d'extract, de mise en tampon de sortie et d'include remplacent Smarty ou Twig sur un petit site, sans syntaxe à apprendre ni cache."
slug = "minimal-php-template"
title = "Une fonction de gabarit PHP de dix lignes suffit à un petit site"

[taxonomies]
tags = ["php", "programmation"]
+++

Tout projet PHP arrive tôt ou tard au point où le HTML et la logique doivent être séparés, et à ce moment la plupart des gens se tournent vers une bibliothèque de gabarits. Smarty, Twig et leurs cousins sont d'excellents logiciels. Ce sont aussi un second langage à apprendre, une étape de compilation, un répertoire de cache à garder accessible en écriture, et quelques milliers de lignes de code entre vous et la page. Pour un petit site, rien de tout cela n'est nécessaire, parce que PHP est déjà un langage de gabarits. Il ne manque qu'une fonction qui l'utilise comme tel.

## La fonction

```php
<?php
function render($template, array $vars = array())
{
    extract($vars, EXTR_SKIP);
    ob_start();
    include $template;
    return ob_get_clean();
}
```

C'est tout. Elle fait trois choses.

`extract()` transforme les clés du tableau en variables locales, de sorte qu'un gabarit peut écrire `$title` au lieu de `$vars['title']`. Le drapeau `EXTR_SKIP` fait qu'une clé nommée `template` ne peut pas écraser le propre paramètre de la fonction.

`ob_start()` active la mise en tampon de sortie, de sorte que tout ce que le gabarit affiche est capturé au lieu d'être envoyé au navigateur.

`include` exécute le fichier de gabarit comme du PHP ordinaire avec ces variables dans sa portée, et `ob_get_clean()` renvoie la sortie capturée sous forme de chaîne et désactive la mise en tampon.

## Un gabarit

Les gabarits sont de simples fichiers PHP qui contiennent surtout du HTML :

```php
<h1><?php echo htmlspecialchars($title); ?></h1>
<ul>
<?php foreach ($items as $item): ?>
    <li><?php echo htmlspecialchars($item); ?></li>
<?php endforeach; ?>
</ul>
```

La syntaxe alternative des structures de contrôle (`foreach ... endforeach`, `if ... endif`) existe précisément pour cet usage. Elle se lit comme un gabarit plutôt que comme du code, et les mots-clés de fermeture gardent l'imbrication visible lorsque les balises sont entremêlées au balisage.

## L'utiliser

```php
<?php
$page = render('templates/list.php', array(
    'title' => 'Things I own',
    'items' => array('a bicycle', 'a piano', 'too many books'),
));

echo render('templates/layout.php', array(
    'title' => 'Things I own',
    'body'  => $page,
));
```

Les gabarits s'imbriquent en rendant le gabarit intérieur dans une chaîne et en la passant au gabarit extérieur comme variable. Un gabarit de mise en page affiche `$body` à l'endroit où va le contenu. Cela vous donne la seule fonctionnalité que les gens veulent vraiment d'un moteur de gabarits, un cadre de page partagé, sans moteur.

## L'échappement

La seule chose qu'un moteur de gabarits vous donne et que cette fonction ne donne pas est l'échappement automatique, et c'est la seule chose qu'il ne faut pas oublier. **Toute valeur venue de l'extérieur du programme passe par `htmlspecialchars()` avant d'être affichée.** Le taper est fastidieux, alors définissez un alias court :

```php
<?php
function e($s)
{
    return htmlspecialchars($s, ENT_QUOTES, 'UTF-8');
}
```

et écrivez `<?php echo e($title); ?>`. Le gabarit ci-dessus devient plus court et la règle devient facile à auditer : tout `echo` sans `e()` autour est un bogue, sauf si la variable est connue pour être du HTML que vous avez produit vous-même, comme `$body` dans la mise en page.

## Pourquoi cela suffit

Un moteur de gabarits justifie son poids quand des graphistes qui ne connaissent pas PHP modifient les gabarits, quand les gabarits viennent d'une source non fiable et doivent être placés dans un bac à sable, ou quand les mêmes gabarits sont rendus par autre chose que PHP. Les petits sites n'ont aucun de ces problèmes. La personne qui modifie le gabarit est celle qui a écrit la fonction.

Ce que les dix lignes vous donnent, c'est exactement ce que le moteur vous donne dans le cas courant : du HTML dans ses propres fichiers, de la logique dans les siens, des variables passées explicitement à travers la frontière, et des mises en page par imbrication. Ce qu'elles vous coûtent, c'est rien. Pas de syntaxe à apprendre au-delà du langage que vous utilisez déjà, pas de cache à invalider, et quand quelque chose tourne mal, la trace d'appels pointe vers une ligne d'un fichier que vous pouvez lire.

J'ai utilisé cette fonction, ou une autre qui lui est indiscernable, sur chaque petit site PHP que j'ai construit. Je n'ai jamais eu besoin de la remplacer.

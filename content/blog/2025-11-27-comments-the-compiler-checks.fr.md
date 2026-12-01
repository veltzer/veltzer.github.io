+++
date = 2025-11-27
description = "Le code mis en commentaire pourrit en silence. Marquons-le pour que le compilateur l'analyse et le vérifie comme du code vivant, et fasse échouer la compilation quand il n'a plus de sens."
slug = "comments-the-compiler-checks"
title = "Le code mis en commentaire devrait quand même compiler"

[taxonomies]
tags = ["programmation", "opinion"]
+++

Toute base de code d'un certain âge contient du code dans des commentaires. Un affichage de débogage que quelqu'un veut garder. Une implémentation alternative qui a perdu un benchmark mais pourrait gagner le prochain. Une fonctionnalité désactivée pour une version et qui sera, tout le monde le jure, réactivée. Le conseil est toujours de tout supprimer, puisque le gestionnaire de versions se souvient, et il est toujours ignoré, parce que personne ne se fait confiance pour le retrouver ensuite dans l'historique.

Je veux proposer autre chose que la suppression. **Le code à l'intérieur d'un commentaire devrait être analysé et vérifié par le langage exactement comme s'il était vivant, et devrait faire échouer la compilation quand il cesse d'avoir un sens.**

## Ce que j'entends par là

Un commentaire spécial, marqué d'une façon ou d'une autre pour que le compilateur sache qu'il doit regarder dedans :

```c
/*@
    log_packet(pkt, sizeof(*pkt));
@*/
```

Le code entre les marqueurs n'est pas compilé dans le programme. Il ne produit aucun code objet, n'exécute rien, ne change rien au binaire. Mais le compilateur l'analyse, résout ses noms et vérifie ses types dans la portée environnante, et si `log_packet` a été renommée, ou si `pkt` n'est plus visible ici, ou si son type a changé au point que l'appel ne convient plus, la compilation échoue avec une erreur qui pointe vers le commentaire.

C'est toute l'idée. Tout ce que le langage vérifie du code vivant, il le vérifie aussi de ce code. La seule chose qu'il ne fait pas, c'est de l'émettre.

## Pourquoi

Le code en commentaire pourrit. Ce n'est pas une opinion ; quiconque a décommenté un bloc vieux de deux ans connaît l'expérience. La moitié des identifiants n'existent plus. Une fonction appelée a gagné un paramètre. Une structure parcourue a été réorganisée. Le bloc gardé « au cas où » est, quand on en a besoin, un casse-tête qui prend plus de temps à résoudre que de le réécrire.

Et il pourrit de façon invisible. Le code vivant qui devient obsolète casse la compilation, donc il est réparé l'après-midi même par la personne qui l'a cassé, qui sait exactement ce qu'elle a changé et pourquoi. Le code mort dans un commentaire casse en silence, et la casse est découverte par quelqu'un d'autre, des années plus tard, sans savoir ce qui a changé entre-temps.

**Le problème n'est pas le coût de l'entretien. C'est le moment où ce coût tombe.** Garder un bloc de code commenté cohérent avec le code autour, une petite correction à la fois à mesure que l'environnement change, est bon marché : un renommage ici, un paramètre là, faits par la personne qui modifie, pendant que la modification est dans sa tête. Faire tout cet entretien d'un coup, plus tard, sans contexte, est coûteux et souvent abandonné. Les commentaires vérifiés déplacent le coût du moment cher vers le moment bon marché.

## L'objection

La réponse évidente est que cela fait du code commenté un fardeau : je ne peux plus mettre quelque chose en commentaire sans le garder correct pour toujours.

Oui. C'est le but. Soit le code mérite d'être gardé, auquel cas il mérite d'être gardé correct, soit il ne le mérite pas, auquel cas le bon geste était celui que tout le monde recommande et que personne ne fait : le supprimer. Le commentaire vérifié force le choix honnête. Le commentaire non vérifié permet d'éviter le choix, et le résultat de cet évitement est le cimetière que tout vieux projet possède.

Il y a un vrai coût dans le cas d'un grand bloc conservé pour référence plutôt que pour réemploi, où la justesse par rapport au code actuel n'est pas ce que l'on veut. Pour ce cas, le commentaire ordinaire existe toujours. Personne ne propose de le supprimer. Le commentaire vérifié est un outil supplémentaire pour le cas précis du code destiné à revenir.

## Ce que cela demanderait

Peu de chose, dans la plupart des langages. L'analyseur doit déjà trouver la fin d'un commentaire ; y repérer un marqueur est une petite extension. Le bloc vérifié est alors analysé comme une liste d'instructions, ou de déclarations, dans la portée où apparaît le commentaire, avec la même résolution de noms et la même vérification de types que le code vivant, puis écarté avant la génération de code. Les langages dotés d'un préprocesseur pourraient en faire une version grossière avec `#if 0`, et certains le font, mais les blocs `#if 0` ne sont pas analysés, ce qui est exactement ce qui manque.

Quelques langages ont rôdé près de cette idée. Les exemples en commentaire de documentation qui sont compilés et exécutés comme des tests relèvent du même instinct appliqué à la documentation : l'exemple du commentaire doit continuer à fonctionner, sinon la compilation échoue. Ce que je décris, c'est cet instinct appliqué au code que vous alliez laisser mort.

## Le principe général

Tout ce que vous gardez devrait être gardé vrai, et le moment le moins cher pour garder quelque chose vrai, c'est en continu. Tout mécanisme qui laisse une chose dériver silencieusement hors de sa justesse, que ce soit un commentaire, un fichier de configuration que personne ne valide ou un document que personne ne régénère, est un mécanisme qui transforme une série de petites corrections bon marché en une seule grosse correction coûteuse au pire moment possible.

Les compilateurs sont très bons pour refuser ce qui est faux. Laissons-les refuser davantage.

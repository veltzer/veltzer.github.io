+++
date = 2026-12-27
description = "L'outil de chaque langage ne connaît que son petit monde. Un projet a besoin d'un seul graphe de dépendances, correct, qui couvre aussi les vérifications, l'empaquetage et le déploiement."
slug = "dont-build-do-it"
title = "Ne le construisez pas, faites-le : pourquoi votre système de build doit tout savoir"

[taxonomies]
tags = ["programmation", "technologie", "opinion"]
+++

*Pourquoi votre système de build doit tout savoir.*

L'industrie du logiciel méprise le build. Nous débattons sans fin des langages, des frameworks et de l'architecture, puis nous livrons le résultat avec un tas de scripts que personne ne comprend entièrement.

La plupart des programmeurs ne savent pas écrire un build correct. Montrez-leur Bazel ou Buck2 et ils y voient une complexité inutile, parce qu'ils n'ont jamais compris le problème que ces systèmes résolvent. Demandez pourquoi un build devrait comparer des sommes de contrôle plutôt que des dates de modification, ou ce qui se passe quand une dépendance n'est pas déclarée, et vous obtiendrez le plus souvent un regard vide. Ce ne sont pas des sujets exotiques. C'est le fondement de la chose qui produit tout ce que nous livrons.

Quand il s'agit du build, les gens de cette industrie sont des idiots. Des idiots paresseux. Ils font confiance aux éditeurs d'outils pour s'en occuper à leur place, et ils ne demandent jamais ce qui arrive quand l'outil de l'éditeur est à court de réponses.

## Le fantasme du langage unique

Faire confiance à l'éditeur fonctionne tant que votre projet est simple et écrit dans un seul langage. Cargo connaît Rust. Maven connaît Java. npm connaît JavaScript. Restez à l'intérieur de la clôture et la vie est belle.

Les vrais projets ne restent pas à l'intérieur de la clôture. Un vrai projet a cinq langages et sept outils. Un script Python génère un fichier d'en-tête C. Le code C devient une bibliothèque. Un programme Rust est lié à cette bibliothèque. La documentation inclut la sortie du programme Rust. Maintenant, modifiez le script Python. Qui sait que la documentation n'est plus à jour ?

Personne. Chaque outil connaît son petit monde et reste aveugle au reste. Le passage d'un outil à l'autre est donc assuré par des personnes, qui lancent les bons scripts, dans le bon ordre, au bon moment. C'est abominable, et c'est aussi sujet aux erreurs que cela en a l'air. Nous sommes des programmeurs. Automatiser exactement ce genre de travail est tout notre métier, et pour nous-mêmes nous le faisons à la main.

## Un seul graphe, et il doit être correct

Un projet a besoin d'un seul graphe de dépendances. Pas un par langage. Un seul, qui couvre chaque fichier source, chaque outil et chaque produit, quel que soit le langage qui l'a fabriqué.

L'accent est sur « correct ». S'il manque une dépendance dans le graphe, vous livrez quelque chose de périmé et personne ne vous le dit. S'il contient une dépendance qui n'est pas réelle, vous reconstruisez pour rien.

C'est aussi de là que vient la vitesse. Un système de build ne peut sauter une étape que s'il est certain que rien de ce dont elle dépend n'a changé. Il ne peut exécuter deux étapes en parallèle que s'il est certain qu'aucune n'a besoin de l'autre. La certitude vient d'un graphe correct. Ceux qui tapent `make clean` « au cas où » vous disent qu'ils ne font pas confiance au leur.

Les outils font partie du graphe, eux aussi. Si vous mettez à jour le compilateur ou le linter, tout ce qu'il a touché est périmé, même si pas une ligne de votre code source n'a changé.

La récompense, quand le graphe est juste, est que vous pouvez tout mettre en cache. Si aucune entrée d'une étape n'a changé, personne n'a besoin de l'exécuter à nouveau : ni vous, ni le cloud, ni le collègue assis à côté de vous. Avec un graphe faux, le même cache vous servira des résultats périmés sans sourciller.

## Le graphe ne s'arrête pas au compilateur

Disons que j'écris une bibliothèque en Rust. Le compilateur a fini, et l'outil de build du langage considère le travail comme à peu près terminé. Mais la bibliothèque doit être empaquetée. Le paquet doit être signé. Le paquet signé doit être envoyé vers un dépôt. Chacune de ces étapes dépend de la précédente. Ce sont des dépendances comme les autres.

Dans la plupart des projets, ces étapes vivent dans un script de CI, qui est une liste de commandes. Une liste ne sait pas ce qui est périmé. C'est la moitié de votre graphe de dépendances, écrite sous une forme qui a oublié les dépendances.

Voici la garantie que je veux, et c'est le cœur du sujet :

**Rien n'est jamais envoyé si quoi que ce soit dont il dépend n'est pas à jour.**

Pas improbable. Pas contraire aux règles. Impossible.

## Faites tout

Une fois que vous avez un tel graphe, il n'y a aucune raison de s'arrêter à la production de fichiers. Vérification de la syntaxe, linting, correction orthographique, validation du HTML, minification du JavaScript, conventions du projet, déploiement : tout cela y a sa place.

Une vérification n'est qu'un nœud de plus dans le graphe. La vérification orthographique d'un document dépend du document et du dictionnaire. Si ni l'un ni l'autre n'a changé, il n'y a rien à faire. Si le dictionnaire a changé, chaque document est vérifié à nouveau, comme il se doit. Et si une vérification échoue, ce qui en dépend n'est pas livré.

Les conventions du projet sont le meilleur exemple. La plupart des équipes les gardent dans un document que personne ne lit. Si le build ne la vérifie pas, ce n'est pas une convention. C'est un vœu.

Cessez donc de penser que « construire » veut dire « compiler ». C'est la vision traditionnelle : du code source entre, un binaire sort, et tout le reste est l'affaire de quelqu'un d'autre. Non. La compilation est une étape parmi d'autres, et certains projets ne compilent rien du tout. Construire, c'est faire tout ce dont le projet a besoin pour fonctionner. Peut-être le mot lui-même est-il le problème, et un meilleur nom serait « faites-le ». Tout ce que le projet a besoin de voir fait, faites-le.

## Ne faites pas confiance, isolez

Comment savoir que le graphe est correct ? Les gens oublient de déclarer des dépendances. L'étape fonctionne quand même, parce que le fichier manquant traîne par hasard sur leur machine. Puis elle échoue sur une autre machine ou, pire, elle réussit avec le mauvais fichier.

La réponse est l'isolation. Un bon système de build exécute chaque étape du graphe dans son propre environnement fermé, qui contient ce que l'étape a déclaré et rien d'autre. Utilisez quelque chose sans le déclarer, et l'étape échoue, sur-le-champ, sur votre propre machine.

Le graphe n'est alors plus une promesse faite par un programmeur. C'est quelque chose que le système de build fait respecter. Une dépendance oubliée n'est pas une surprise le jour de la livraison mais un message d'erreur que vous corrigez en une minute.

## La distribution devient facile

Une fois le graphe correct et chaque étape isolée, l'endroit où une étape s'exécute n'a presque plus d'importance. Le système de build peut envoyer les entrées à une autre machine, y exécuter l'étape et rapporter le résultat. Les étapes qui ne dépendent pas les unes des autres peuvent tourner sur cent machines en même temps.

On voit les builds distribués comme un art occulte, réservé aux entreprises géantes. La partie difficile n'a jamais été le réseau. La partie difficile est de savoir de quoi chaque étape dépend réellement, et si votre graphe est correct, vous l'avez déjà faite.

## Demandez-lui pourquoi

Un système de build qui sait tout devrait aussi pouvoir s'expliquer. Pourquoi ce fichier a-t-il été reconstruit ? Qu'est-ce qui sera affecté si je modifie celui-là ? Quels produits dépendent de cette bibliothèque ?

Avec un seul graphe correct, ce sont des questions simples aux réponses exactes. Avec un tas de scripts, la réponse consiste à trouver la personne qui les a écrits et à espérer qu'elle travaille encore ici.

## La trahison des IDE

Et puis il y a les environnements de développement, qui ont trahi la programmation. Les gens s'en servent comme outils de build, et comme outils de build ils sont épouvantables.

Ils sont séduisants, je l'admets. Demandez un nouveau projet Python et vous l'obtenez, environnement virtuel compris. Ce que vous n'obtenez pas, c'est un build qui tourne sans l'IDE : dans un conteneur Docker, dans le cloud, dans votre pipeline CI/CD. Or c'est celui-là, votre vrai système de build. C'est lui qui décide de ce que vos utilisateurs reçoivent.

Vous en avez donc deux, maintenant. Un dans l'éditeur, un dans le pipeline, avec des versions différentes, des options différentes et des opinions différentes. Ils s'éloignent l'un de l'autre, et vous le découvrez quand le pipeline échoue sur quelque chose que votre éditeur n'a jamais mentionné.

Je ne veux pas deux systèmes de build. J'en veux un, et je veux qu'il se comporte de la même façon sur mon portable, dans un conteneur et dans le cloud. Chaque avertissement que je vois dans mon environnement de développement doit être exactement celui que j'obtiens quand je lance le build sans interface. L'IDE est le bienvenu pour afficher joliment les résultats. Il n'est pas le bienvenu pour avoir les siens.

## Prenez le build au sérieux

Rien de tout cela n'est impossible. Les idées sont anciennes et bien comprises : déclarez vos dépendances complètement, comparez les contenus plutôt que les dates, gardez tout dans un seul graphe, exécutez la même chose partout. Si vous les rejetez, rejetez-les parce que vous avez compris le problème et que vous avez une meilleure réponse, pas parce que votre IDE a un bouton vert.

Qu'est-ce qu'un projet, après tout ? Nous aimons dire que c'est le code source, mais le code source à lui seul n'est qu'un dossier de fichiers texte. Ce qui en fait une seule chose, ce sont les relations entre eux : ceci est fabriqué à partir de cela, ceci doit être vérifié avant cela, ceci ne sort pas de la maison tant que tout cela n'est pas prêt. Le build est l'endroit où ces relations sont écrites. C'est le seul endroit du projet qui connaît le tout, alors que chaque autre partie ne connaît qu'elle-même. C'est pourquoi le build ne se tient pas à côté du projet, à son service. Il se tient au centre, et tout le reste s'organise autour de lui.

Le build n'est pas une corvée qui vient après la programmation. C'est le programme qui fabrique tous vos autres programmes. Écrivez-le comme s'il comptait.

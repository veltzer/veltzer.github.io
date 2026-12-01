+++
date = 2026-12-01
description = "La science a besoin de la relecture par les pairs et de la réplication parce que personne ne voit ses propres erreurs. Le logiciel a besoin de relecteurs pour la même raison : la revue de code est de l'épistémologie à l'œuvre."
slug = "code-review-peer-review"
title = "La revue de code est une relecture par les pairs"

[taxonomies]
tags = ["programmation", "science", "épistémologie"]
+++

*Là où l'ingénierie rencontre l'épistémologie.*

Tout programmeur a connu cette expérience. Vous écrivez une fonction, vous la relisez trois fois, vous l'exécutez, et vous êtes sûr qu'elle est correcte. Vous l'envoyez en revue. En cinq minutes, un collègue pointe une ligne et demande : que se passe-t-il ici quand la liste est vide ?

Rien dans votre tête n'était faux. Vous n'êtes pas stupide, ni négligent. Vous ne pouviez simplement pas le voir. Et la raison pour laquelle vous ne pouviez pas le voir est la même que celle pour laquelle la science a inventé la relecture par les pairs.

## Pourquoi on ne peut pas vérifier son propre travail

Quand vous relisez votre propre code, vous ne lisez pas le code. Vous lisez ce que vous aviez l'intention d'écrire. Votre cerveau comble l'intention et saute par-dessus le texte. La même chose se produit quand vous relisez votre propre essai et manquez un mot doublé qu'un inconnu repère aussitôt.

Ce n'est pas un défaut personnel. C'est la façon dont fonctionnent les esprits. L'auteur d'un travail en porte un modèle dans sa tête, et c'est exactement à ce modèle qu'il compare le travail. Toute erreur qui se trouve aussi dans le modèle est invisible. L'erreur d'un cran que vous avez faite parce que vous aviez mal compris l'API est la même que vous « vérifierez » en relisant, parce que le malentendu est toujours là.

Ajoutez à cela les biais humains ordinaires. Nous sommes attachés à ce que nous avons fait. Nous voulons que ce soit terminé. Nous cherchons la confirmation que cela marche et cessons de chercher dès que nous en trouvons. Un scientifique qui a passé trois ans sur une expérience est exactement dans la même position qu'un programmeur qui a passé trois jours sur une fonctionnalité : la personne la moins capable de juger le travail est celle qui l'a fait.

## Ce que la science a compris

La science n'est pas devenue fiable parce que les scientifiques seraient exceptionnellement honnêtes ou exceptionnellement intelligents. Elle est devenue fiable parce qu'elle a cessé de faire confiance aux individus et a bâti des procédures autour d'eux.

La relecture par les pairs envoie un article à des gens qui ne l'ont pas écrit et leur demande d'y trouver ce qui ne va pas. La réplication demande à un autre laboratoire, avec un autre équipement et d'autres présupposés, d'obtenir le même résultat. La publication expose la méthode pour que chacun puisse l'attaquer. Aucune de ces pratiques ne suppose que l'auteur original a tort. Elles supposent que l'auteur original est la seule personne qui ne peut pas le voir.

J'ai soutenu dans [La rationalité est l'exception](@/blog/2026-09-25-rationality-is-the-exception.md) que le raisonnement fiable repose sur des échafaudages de ce genre, et non sur les bonnes intentions des gens qui sont à l'intérieur. La science n'est pas un groupe de gens rationnels. C'est un ensemble d'institutions qui produisent des résultats rationnels à partir de gens ordinaires, biaisés, attachés à leur travail.

L'ingénierie logicielle est arrivée aux mêmes institutions, surtout par tâtonnements, et sans remarquer qu'elle redécouvrait l'épistémologie.

## La correspondance est presque exacte

Regardez ce que fait une équipe d'ingénierie en bonne santé et mettez-le à côté de ce que fait la science.

**La revue de code est la relecture par les pairs.** Quelqu'un qui n'a pas écrit la modification la lit avant qu'elle soit acceptée, et la modification n'entre pas tant qu'il n'est pas satisfait. Le travail du relecteur n'est pas d'admirer l'ouvrage mais de trouver le problème que l'auteur ne pouvait pas voir.

**Les tests sont la réplication.** Un test est une affirmation que le code fait ce qu'il dit, écrite sous une forme que chacun peut rejouer à tout moment. Un résultat qui ne marche que sur la machine de l'auteur est comme une expérience que seul un laboratoire peut reproduire : ce n'est pas encore de la connaissance.

**L'intégration continue est l'exigence de reproductibilité.** Une machine vierge, sans rien que l'auteur ait oublié de mentionner, construit le code à partir de zéro et exécute toutes les vérifications. « Ça marche chez moi » est la version logicielle d'une méthode non publiée.

**Le logiciel libre est la publication.** Les listes de diffusion du noyau, où les correctifs sont publiés ouvertement et mis en pièces par des inconnus, ressemblent beaucoup plus à une revue scientifique qu'à une entreprise. J'ai écrit sur cette ressemblance dès 2012, dans [Le logiciel de base devient une université](@/blog/2012-05-13-software-as-academia.md). La loi de Linus, « avec assez de paires d'yeux, tous les bogues sont superficiels », est une affirmation sur la relecture par les pairs.

**Le contrôle de version est le cahier de laboratoire.** Chaque modification est consignée, datée et attribuée, si bien que lorsque quelque chose casse, on peut savoir exactement ce qui a changé et qui a raisonné dessus.

## Les mêmes modes de défaillance aussi

Le parallèle vaut aussi pour les échecs, ce qui est le meilleur signe qu'il est réel.

Un relecteur qui approuve une modification de mille lignes après deux minutes fait ce que fait un rapporteur qui laisse passer un article venu d'un laboratoire célèbre. La relecture a eu lieu sur le papier et non dans les faits. Une culture du tampon produit du code « relu » comme certaines revues ont « relu par des pairs » des articles qui ont ensuite été rétractés.

Dans les deux mondes, les relecteurs vérifient ce qui est facile à vérifier. Dans le code, on discute des noms de variables et de l'emplacement des accolades pendant que la situation de concurrence passe sans être touchée. En science, les rapporteurs discutent de la formulation du résumé pendant que personne ne refait tourner les statistiques. On appelle parfois cela la loi de trivialité de Parkinson, d'après le comité qui passe une heure sur la couleur du hangar à vélos et cinq minutes sur la centrale nucléaire.

Et dans les deux mondes, la barrière n'est aussi bonne que ce qu'on lui permet de vérifier. Une suite de tests que personne n'a le droit de faire échouer, où l'on répare un build rouge en désactivant la vérification, ressemble à une revue qui ne publie que des résultats positifs. Elle a l'air rigoureuse et ne certifie rien.

## Ce que cela implique pour votre façon de relire

Si la revue de code est une relecture par les pairs, plusieurs choses s'ensuivent.

**Relisez le raisonnement, pas seulement le texte.** Un bon rapporteur demande si la conclusion découle des preuves. Un bon relecteur demande si le code fait ce que la modification prétend, dans les conditions qu'il rencontrera réellement : la liste vide, le réseau qui expire, le second utilisateur qui clique au même instant.

**Les petites modifications reçoivent une vraie revue.** Un rapporteur peut évaluer soigneusement une affirmation. Personne ne peut en évaluer cinquante regroupées dans un seul article. Gardez les modifications assez petites pour que le relecteur puisse réellement les tenir en tête.

**L'ancienneté de l'auteur n'a aucune importance.** La science fonctionne parce qu'un doctorant peut réfuter un prix Nobel. Une équipe où le code de l'ingénieur senior entre sans relecture a décidé que les erreurs de certains seraient invisibles à dessein.

**Être corrigé, c'est le système qui fonctionne.** Un scientifique dont l'article revient avec des objections n'a pas été insulté. Un programmeur dont la demande de fusion revient avec des commentaires n'a pas échoué. La revue a trouvé l'erreur avant que la réalité ne le fasse, ce qui est tout l'intérêt.

## Pas un rituel

Beaucoup d'équipes traitent la revue de code comme une étape bureaucratique, une case à cocher avant la fusion. Beaucoup de scientifiques ressentent la même chose à propos de la relecture par les pairs. Les uns comme les autres prennent la procédure pour une formalité.

Ce n'est pas une formalité. C'est la réponse à un vrai problème : personne ne peut voir ses propres erreurs, et le coût d'une erreur que personne n'a vue est payé plus tard, par quelqu'un d'autre, à un prix plus élevé. La science a trouvé une solution à ce problème en trois siècles. Le logiciel a trouvé la même solution en quelques décennies. La solution est la même parce que le problème est le même.

Alors quand quelqu'un demande pourquoi votre équipe s'embarrasse de revue de code, la réponse n'est pas « parce que le processus le dit ». La réponse est celle que donne la science : parce que celui qui l'a écrit est la dernière personne à qui l'on devrait se fier pour dire que c'est juste.

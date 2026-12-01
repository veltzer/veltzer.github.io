+++
date = 2010-08-08
description = "Huit mois après le rachat de Sun, Oracle a montré que le logiciel libre d'une seule entreprise ne dure que tant qu'il l'arrange. Seule une communauté capable de forker est vraiment ouverte."
slug = "oracle-after-sun"
title = "Oracle a racheté Sun et a montré à quoi sert pour lui le logiciel libre"

[taxonomies]
tags = ["logiciel-libre", "opinion", "histoire"]
+++

Lorsqu'Oracle a finalisé le rachat de Sun Microsystems au début de cette année, il a hérité d'un étrange portefeuille. Sun avait passé sa dernière décennie à transformer ses joyaux en projets libres : Solaris, Java, la suite OpenOffice, MySQL, le serveur de build Hudson. Certains de ces projets avaient été publiés sous des licences libres, avec de vraies communautés autour d'eux. Le pari de Sun était que l'ouverture maintiendrait la pertinence de ces technologies là où l'activité matérielle n'y parvenait plus.

Huit mois plus tard, nous savons à quoi Oracle destine ce portefeuille. Autant le mettre par écrit pendant que le schéma est encore frais.

## OpenSolaris

OpenSolaris était la version libre du système d'exploitation de Sun, avec une communauté, un calendrier de versions et un conseil de gouvernance. Sous Oracle, les versions se sont arrêtées. La communauté a attendu une déclaration, n'en a reçu aucune, et ce mois-ci le conseil de gouvernance s'est dissous de lui-même. La position d'Oracle, pour autant qu'on puisse la déduire de ses actes, est que le code source de Solaris paraîtra après les versions plutôt qu'avant, si tant est qu'il paraisse.

Un projet libre n'est pas du code. C'est le processus par lequel des personnes extérieures peuvent voir et façonner le code au fur et à mesure qu'il s'écrit. Retirez cela et il reste un dépôt de sources, qui est tout autre chose sous la même licence.

## Le procès autour de Java

Cette semaine, Oracle a poursuivi Google en justice, affirmant que l'usage de Java par Android viole des brevets et des droits d'auteur qu'Oracle détient désormais. Sun avait passé des années à présenter Java comme une plateforme ouverte, en publiant son implémentation sous GPL et en accueillant publiquement Android. Oracle a hérité de la plateforme et, en quelques mois, s'en est servi comme fondement d'un procès contre la plus belle réussite bâtie dessus.

Quelle que soit la décision des tribunaux, le message est délivré à tous ceux qui construisent sur Java : **l'ouverture de la plateforme dure exactement aussi longtemps que son propriétaire y trouve son compte.** Une promesse juridiquement non contraignante est une humeur, et les humeurs changent avec le propriétaire.

## Hudson et OpenOffice

Deux épisodes plus modestes vont dans le même sens.

Hudson, le serveur d'intégration continue sur lequel une bonne partie de l'industrie fait tourner ses builds, était développé au grand jour sous Sun. Oracle a revendiqué le contrôle du nom du projet et de son infrastructure, et les développeurs discutent ouvertement de la nécessité de déménager le projet ailleurs et de le renommer pour continuer à y travailler comme ils l'ont toujours fait.

De même, la communauté d'OpenOffice a commencé à parler de sa propre fondation. Quand les contributeurs d'un projet se mettent à planifier leur départ, le propriétaire leur a déjà dit quelque chose.

## Le schéma

Aucun de ces événements n'est choquant pris isolément. Les entreprises abandonnent des produits, font valoir leurs brevets et protègent leurs marques en permanence. Ce qui est instructif, c'est de les voir tous ensemble, appliqués à un portefeuille constitué sur la prémisse inverse.

La théorie de Sun était que le logiciel libre est une stratégie : donner la plateforme, bâtir l'écosystème, vendre ce dont l'écosystème a besoin. La théorie d'Oracle, révélée par sa conduite, est que le logiciel libre est un actif : quelque chose qu'on possède, et donc qu'on peut fermer, dont on peut tirer un procès, ou qu'on peut reprendre.

**La différence ne tient pas à la licence. Elle tient à ce que le propriétaire voie dans la communauté un partenaire ou un passif.** Sun, malgré tous ses échecs, y voyait un partenaire. Oracle y voit un ensemble de gens qui utilisent sa propriété.

## Ce qu'il faut en tirer

Il y a deux leçons, et elles ne concernent pas Oracle.

La première s'adresse à quiconque dépend d'un projet appartenant à une seule entreprise : la licence vous dit ce que vous avez le droit de faire avec le code que vous avez déjà, et rien de plus. Elle ne dit pas si la prochaine version existera, si elle sera ouverte, ni si elle sera à l'abri des procès. Cela dépend du propriétaire, et le propriétaire peut changer un vendredi.

La seconde s'adresse aux projets eux-mêmes. Ceux qui survivront cette année sont ceux dont la communauté est capable de forker et de continuer : prendre le code, le renommer et maintenir le processus en vie sans l'autorisation du propriétaire. Cette capacité, et non le texte de la licence, est ce qui rend un projet véritablement ouvert. Les développeurs de Hudson l'ont compris et s'y préparent. La communauté d'OpenOffice aussi. La communauté d'OpenSolaris, qui dépendait d'Oracle pour continuer à publier, l'a appris à ses dépens.

Oracle a donc rendu un petit service au monde du logiciel libre. En une seule année civile et avec un seul portefeuille, il a montré exactement quelle sorte d'ouverture était réelle et laquelle n'avait jamais été qu'une politique d'entreprise.

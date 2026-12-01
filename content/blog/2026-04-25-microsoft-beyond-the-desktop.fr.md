+++
date = 2026-04-25
description = "Posséder la couche sur laquelle tout tournait a figé les puces sur une seule architecture, taxé chaque PC et financé indirectement l'attaque de SCO contre Linux. Le coût, ce sont toutes les directions que l'industrie n'a pas pu prendre."
slug = "microsoft-beyond-the-desktop"
title = "Les dégâts de Microsoft n'ont jamais concerné surtout le bureau"

[taxonomies]
tags = ["windows", "histoire", "opinion"]
+++

J'ai [déjà écrit](@/blog/2026-03-28-windows-damage-to-tech.md) ce qu'il en a coûté à l'industrie de former une génération de développeurs sur un système d'exploitation sur lequel rien ne tournait en production. Ce billet portait sur le bureau du développeur. Celui-ci traite de tout le reste, parce que le bureau était le plus petit des problèmes, et parce que j'ai débattu du reste à l'époque et que je voudrais consigner comment le débat a fini.

## L'interface d'un système d'exploitation est une infrastructure

Commençons par ce qu'est réellement l'interface de programmation d'un système d'exploitation. Toute application d'une plateforme est écrite contre elle. Tout pilote, toute bibliothèque, tout outil. C'est le réseau routier de l'informatique : non pas un produit qu'on choisit, mais la surface sur laquelle tout le reste doit rouler.

Nous le comprenons des routes, de l'eau et du réseau électrique, et nous les réglementons en conséquence. Personne ne trouve acceptable qu'une entreprise privée possède la seule route d'accès à une ville et la tarife et la façonne à son avantage.

**Pendant vingt ans, l'interface du système d'exploitation dominant dans le monde a appartenu à une seule entreprise qui a fait exactement cela**, et nous l'avons traité comme un arrangement commercial ordinaire. L'interface était documentée de façon sélective. Elle changeait quand le changement désavantageait un concurrent. Les applications de l'entreprise elle-même en savaient sur elle des choses que celles des autres ignoraient. Les États-Unis comme l'Union européenne ont fini par constater que c'était bien ainsi que la plateforme avait été utilisée, et les remèdes ont été timides et tardifs.

Le point n'est pas qu'un monopole existait. Les monopoles vont et viennent. Le point est que ce qui était monopolisé était une infrastructure, et que nous avons laissé gérer une infrastructure comme un produit.

## L'industrie des puces maintenue en place

Le deuxième coût est plus difficile à voir, parce que c'est le coût de choses qui ne se sont pas produites.

Pendant la majeure partie de l'ère de l'informatique personnelle, il n'y avait qu'une architecture de processeur qui comptait, parce qu'il n'y avait qu'un système d'exploitation qui comptait et qu'il tournait sur cette architecture. Les deux entreprises avaient un intérêt commun à ce qu'il en reste ainsi. Une conception de processeur concurrente devait franchir un seuil qu'aucun mérite technique ne permettait de franchir : elle devait faire tourner le logiciel, et le logiciel tournait sur l'architecture en place.

Ainsi, pendant deux décennies, le matériel a progressé selon un seul axe, la fréquence d'horloge puis le nombre de coeurs, à l'intérieur d'un seul jeu d'instructions, parce que c'était la seule direction dans laquelle une amélioration pouvait se vendre. Tout le reste, et il y avait beaucoup d'autres choses conçues dans les laboratoires, ne pouvait pas franchir la plateforme.

Quand le verrou a enfin cédé, il a cédé de l'extérieur. Il a fallu toute une nouvelle classe d'appareils, le téléphone, tournant sous un autre système d'exploitation, pour rendre une autre architecture commercialement viable. Voilà ce qu'il en coûte de déloger un monopole d'infrastructure : on ne peut pas le faire sur le mérite, il faut attendre que le terrain change.

## Prix et conduite

Deux points plus mineurs, rapidement.

Une licence de système d'exploitation était tarifée comme un bien rare. Elle ne l'était pas ; la copie marginale ne coûtait rien. Le prix était ce que le verrou permettait, et il était payé sur chaque machine vendue, que l'acheteur veuille ou non le logiciel, parce que les fabricants étaient contractuellement dissuadés d'en livrer un autre. Les économistes appellent cela une taxe, et ils ont raison.

Et la conduite envers tout ce qui menaçait l'arrangement était agressive d'une façon que les archives documentent en détail. La correspondance interne produite dans les procès antitrust décrit les concurrents comme des choses à priver d'air. Des standards étaient embrassés pour être étendus jusqu'à l'incompatibilité. Les partenaires qui s'écartaient étaient punis. Rien de tout cela n'est controversé aujourd'hui ; c'est dans les conclusions des tribunaux.

## L'épisode SCO

Puis, en 2003, une société appelée SCO a annoncé que Linux violait ses droits sur Unix et s'est mise à poursuivre utilisateurs et fournisseurs. Les revendications étaient faibles et ont fini par être rejetées. Ce qui a rendu l'épisode instructif, c'est l'argent.

Une firme appelée BayStar Capital a investi cinquante millions de dollars dans SCO pour financer le contentieux. Il est apparu plus tard, et BayStar l'a dit publiquement, que Microsoft leur avait adressé cette affaire. Microsoft achetait aussi à SCO des licences Unix à la même époque, pour des raisons que personne hors de l'entreprise n'a trouvées convaincantes.

Quelle qu'ait été l'intention, l'effet était qu'un procès dont la fonction principale était d'effrayer les entreprises pour les éloigner de Linux était financé, indirectement, par l'entreprise que Linux menaçait. La peur a fonctionné quelques années. Puis elle a cessé de fonctionner, parce que le procès a échoué et que la peur n'avait plus rien sur quoi s'appuyer.

## Ce que j'ai soutenu alors

J'avais écrit à l'époque un argumentaire ouvert à l'attention du monde des affaires, et je veux l'énoncer parce qu'il s'est révélé juste d'une façon que je n'attendais pas tout à fait.

L'argument n'était pas que les monopoles sont mauvais. C'était une prévision. Si l'on admet que les systèmes d'exploitation libres ne vont pas disparaître, alors le secteur technologique devra tôt ou tard s'y adapter, et **chaque année de retard rend l'adaptation plus coûteuse.** Freiner Linux n'empêche pas la transition. Cela empile plus haut son coût, à payer d'un seul coup plus tard. La formation sur Windows, l'outillage pour Windows, les produits bâtis sur Windows : tout devient un investissement échoué le jour où la plateforme cesse d'être la plateforme.

Voici comment les choses se sont passées. La transition a bien eu lieu, mais pas sur le bureau, où tout le monde regardait. Elle a eu lieu dans la salle des serveurs, dans le téléphone, dans le cloud, dans les appareils embarqués, dans le supercalculateur. Linux est devenu le système d'exploitation de pratiquement tout sauf du bureau, et le bureau a cessé d'être l'endroit où l'informatique se passait.

Et le coût a été payé exactement comme prévu. Des décennies de compétences propres à Windows ont dû être réapprises. Des catégories entières d'outils n'existaient que pour combler un fossé qui n'aurait pas dû exister. Les entreprises qui avaient tout parié sur la plateforme en place se sont reconstruites ou ont disparu. Microsoft lui-même a fini par livrer Linux à l'intérieur de Windows, ce qui est aussi proche d'une concession formelle qu'une entreprise puisse en faire.

## La leçon qui n'a pas été retenue

La leçon ne concerne pas une seule entreprise, qui est depuis devenue un citoyen raisonnable du monde open source et qui est maintenant un lointain second dans les guerres de plateformes qu'elle avait jadis gagnées.

La leçon concerne l'infrastructure. **Quand une couche sur laquelle tout tourne appartient à une seule partie, le coût n'est pas le prix. Le coût, ce sont toutes les directions que l'industrie n'a pas pu prendre.** Nous avons vu ce coût payé une fois, pendant environ vingt-cinq ans, et nous le laissons se payer de nouveau dans les plateformes qui ont remplacé le système d'exploitation comme surface sur laquelle tout tourne. Les noms ont changé. La structure, non.

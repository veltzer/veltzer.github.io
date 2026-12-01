+++
date = 2010-07-21
description = "Un alias shell d'une ligne, date +'%F %T', affiche la date et l'heure courantes au format MySQL, prêtes à être collées dans les éditeurs de base de données qui refusent le SQL."
slug = "mysql-dates-command-line"
title = "Produire des dates MySQL en ligne de commande"

[taxonomies]
tags = ["mysql", "linux", "ligne-de-commande"]
+++

Je me retrouve souvent à devoir insérer des données à la main dans une base MySQL avec un éditeur de base de données quelconque. Dans un éditeur de base de données, on saisit manuellement des valeurs dans les cellules d'une table, et dans la plupart on n'a pas le droit d'entrer une expression SQL (MySQL Query Browser en est l'exemple type). Il me faut alors un moyen de générer rapidement en ligne de commande la date et l'heure courantes au format MySQL. J'utilise généralement :

`alias date_mysql="date +'%F %T'"`

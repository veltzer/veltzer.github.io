+++
date = 2011-04-24
description = "Une petite fonction Perl qui formate l'heure locale courante en chaîne datetime MySQL, prête à être insérée dans une colonne datetime."
slug = "mysql-dates-from-perl"
title = "Produire des dates MySQL depuis Perl"

[taxonomies]
tags = ["perl", "mysql", "programmation"]
+++

Vous avez déjà écrit un petit script Perl et voulu insérer la date et l'heure courantes dans une base MySQL ? Voici la fonction qui le fait. Elle convient à une colonne de type 'datetime'.

```perl
# function to return the current time in mysql format
sub mysql_now() {
        my($sec,$min,$hour,$mday,$mon,$year,$wday, $yday,$isdst)=localtime(time);
        my($result)=sprintf("%4d-%02d-%02d %02d:%02d:%02d",$year+1900,$mon+1,$mday,$hour,$min,$sec);
        return $result;
}
```

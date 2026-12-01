+++
date = 2010-07-02
description = "La syntaxe des expressions régulières de grep est trop limitée pour traquer les défauts dans des fichiers source ; voici donc un court script Perl qui fait le travail de grep avec les expressions régulières bien plus puissantes de Perl."
slug = "grep-is-broken"
title = "Grep est cassé : utilisez perl à la place"

[taxonomies]
tags = ["perl", "linux", "ligne-de-commande"]
+++

En enchaînant diverses combinaisons de grep(1) pour trouver divers défauts dans des fichiers source, je me suis heurté aux difficultés inhérentes à grep(1). La syntaxe des expressions régulières de grep(1) semble très limitée ; mieux vaut donc résoudre ces problèmes avec perl, dont la prise en charge des expressions régulières est fantastique. Un petit script peut répondre à tous vos besoins de recherche. Le voici. Envoyez vos corrections en commentaire, et je les intégrerai si vous voulez ajouter des fonctionnalités.

*(Note : cet article a été importé d'un ancien blogue WordPress, et l'import a mangé les
caractères `<` du script, emportant avec eux la condition de la boucle, le `open` et la
ligne `while`. Le listing ci-dessous est reconstitué. Remarquez que la ligne `while`
utilise `my $line` plutôt que le style `my($line)` employé ailleurs ici : la forme entre
parenthèses place la lecture en contexte de liste, qui ne lit que la première ligne de
chaque fichier.)*

```perl
#!/usr/bin/perl -w

# This is a general script to grep using perl to overcome some of the deficiencies
# of grep(1) grepping...

use strict;
use diagnostics;

my($pattern)=$ARGV[0];
my($debug)=0;
my($print_filename)=1;

for(my($i)=1;$i<@ARGV;$i++) {
        my($filename)=$ARGV[$i];
        if($debug) {
                print "doing file [$filename]\n";
        }
        open(FILE,"<",$filename) || die("unable to open file [$filename]: $!");
        while(my $line=<FILE>) {
                if($line=~$pattern) {
                        if($print_filename) {
                                print $filename.": ";
                        }
                        print $line;
                }
        }
        close(FILE) || die("unable to close file [$filename]: $!");
}
```

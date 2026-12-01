+++
date = 2010-06-11
description = "Les fichiers /proc de Solaris sont binaires ; ce petit script Perl trouve un processus par son nom avec pgrep et filtre ps -eL pour n'afficher que ses threads."
slug = "solaris-thread-info"
title = "Obtenir des informations sur les threads sous Solaris"

[taxonomies]
tags = ["administration-système", "perl"]
+++

Dans le cadre d'une croisade pour traquer des bogues dans un programme C++ tournant sous Solaris, j'ai eu besoin d'obtenir des informations sur tous les threads appartenant à un certain processus.

Le programme est écrit ainsi parce qu'on a rarement besoin des informations sur tous les threads du système, mais plutôt sur ceux d'un processus donné. Une autre façon d'obtenir ces informations passe par le système de fichiers /proc, mais malheureusement (ou heureusement ?!?) les fichiers de ce système de fichiers Solaris ont généralement un contenu binaire, contrairement au contenu textuel que l'on trouve d'ordinaire sous Linux.

```perl
#!/usr/bin/perl -w

# Give this script the name of a process and it will show you thread
# infomation about your process...

use strict;
use diagnostics;

if(@ARGV<1) {
    die("usage myps.pl [process names...]");
}

for(my($p)=0;$p<@ARGV;$p++) {
    my($pname)=$ARGV[$p];
    print "showing diagnostics information for process $pname\
";

    # first lets find out the pid of the process
    my($pid)=`pgrep $pname`;
    chop($pid);
    print "The process id of the process is $pid\
";

    # now lets print all the thread info for that process...
    my(@lines)=`ps -eL`;
    for(my($i)=0;$i<@lines;$i++) {
        my($line)=$lines[$i];
        my(@fields)=split(" ",$line);
        if($fields[0] eq $pid) {
            print $line;
            #print(join('-',@fields));
        }
    }
}
```

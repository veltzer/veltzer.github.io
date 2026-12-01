+++
date = 2011-08-14
description = "La plupart des scripts Perl appellent system() de travers : une chaîne analysée par le shell et une valeur de retour ignorée. Utilisez la forme en liste, décodez le statut de sortie et n'essayez jamais de vous en sortir par le quoting."
slug = "perl-system-properly"
title = "Comment appeler system() en Perl sans se brûler"

[taxonomies]
tags = ["programmation", "perl"]
+++

Tout script Perl qui existe depuis assez longtemps finit par appeler un programme externe. Et presque tous le font mal, de la même façon, en trois points : ils construisent une chaîne de commande, ils ignorent la valeur de retour, et ils laissent le shell interpréter des données qu'il n'aurait jamais dû interpréter. Voici la version qui ne mord pas.

## La forme en liste, pas la chaîne

`system` a deux conventions d'appel, et toute l'histoire tient dans leur différence.

```perl
# Wrong: one string, handed to /bin/sh
system("cp $src $dst");

# Right: a list, executed directly
system("cp", $src, $dst);
```

La forme en chaîne transmet toute la ligne au shell. Le shell la découpe alors selon les espaces, développe les jokers, interprète les guillemets et respecte chaque métacaractère qu'il connaît. Si `$src` vaut `my file.txt`, vous copiez deux fichiers qui n'existent pas. S'il vaut `; rm -rf ~`, votre après-midi sera bien pire.

La forme en liste évite complètement le shell. Perl appelle `execvp` avec les arguments exactement tels que vous les avez donnés. Un nom de fichier avec une espace est un seul argument. Un nom de fichier avec un point-virgule est un seul argument. Rien n'est interprété, parce que rien n'est analysé.

**La règle est simple : dès qu'il y a plus d'un élément, utilisez la forme en liste.** La forme en chaîne ne se défend que lorsque vous voulez vraiment le shell, pour un tube ou une redirection, et même alors il vaut mieux faire la redirection en Perl.

## Vérifier la valeur de retour, et la vérifier correctement

`system` ne meurt pas en cas d'échec. Elle retourne, et la valeur de retour n'est pas celle qu'on attend.

```perl
my $rc = system("make", "all");
```

`$rc` est le statut d'attente brut, la même valeur que celle qui arrive dans `$?`. Elle regroupe trois choses : le code de sortie dans l'octet de poids fort, le signal qui a tué le fils dans les sept bits de poids faible, et un indicateur de core dump. Un fils qui est sorti avec le statut 1 donne 256. Un fils tué par SIGSEGV donne 11. Un fils qui n'a pas pu être lancé du tout donne -1.

Il faut donc le décoder :

```perl
my $rc = system("make", "all");
if ($rc == -1) {
    die "failed to execute make: $!";
}
elsif ($rc & 127) {
    die sprintf("make died with signal %d%s",
        ($rc & 127), ($rc & 128) ? ", core dumped" : "");
}
elsif ($rc >> 8) {
    die sprintf("make exited with status %d", $rc >> 8);
}
```

C'est verbeux, et c'est pourquoi personne ne l'écrit, et c'est pourquoi les scripts continuent tranquillement après l'échec de la compilation. Enveloppez-le une fois pour toutes :

```perl
sub run {
    my @cmd = @_;
    my $rc = system(@cmd);
    return if $rc == 0;
    my $desc = join(" ", @cmd);
    die "failed to execute [$desc]: $!\n" if $rc == -1;
    die sprintf("[%s] died with signal %d\n", $desc, $rc & 127) if $rc & 127;
    die sprintf("[%s] exited with status %d\n", $desc, $rc >> 8);
}

run("make", "all");
run("cp", $src, $dst);
```

Désormais, une commande qui échoue arrête le script avec un message qui dit ce qui a échoué et comment. **Un appel externe non vérifié est un appel qu'on a déclaré sans importance**, et s'il était sans importance, vous ne le lanceriez pas.

## Capturer la sortie

`system` retourne le statut et laisse le fils écrire sur votre sortie standard. Quand on veut la sortie elle-même, le réflexe est d'utiliser les apostrophes inverses :

```perl
my $out = `ls $dir`;
```

Les apostrophes inverses ont exactement le problème de la forme en chaîne : le tout passe par le shell. Les Perl récents acceptent une forme en liste pour `readpipe`, mais la réponse portable est d'ouvrir un tube à partir d'une liste :

```perl
open(my $fh, "-|", "ls", "-l", $dir)
    or die "cannot run ls: $!";
my @lines = <$fh>;
close($fh) or die "ls failed with status " . ($? >> 8);
```

L'`open` à trois arguments avec `-|` comme mode exécute la commande avec une liste, sans shell, et vous donne un descripteur sur sa sortie. Le `close` retourne faux si le fils a échoué, et `$?` contient le statut : la vérification vient gratuitement.

Pour tout ce qui est plus élaboré, stdout et stderr ensemble, alimenter stdin, délais d'expiration, utilisez `IPC::Open3` de la distribution de base ou `IPC::Run` du CPAN. Ne construisez pas une chaîne de pipeline pour la confier au shell.

## Le quoting n'est pas une solution

Quelqu'un dira : il suffit de mettre les variables entre guillemets.

```perl
system("cp '$src' '$dst'");   # still wrong
```

Et si `$src` contient une apostrophe ? On l'échappe. Et s'il contient un saut de ligne, une barre oblique inverse, ou un dollar entre guillemets doubles ? Les règles du quoting du shell sont complexes et diffèrent d'un shell à l'autre, et chaque couche d'échappement que vous ajoutez est un endroit de plus où se tromper. `String::ShellQuote` le fait correctement si vous y tenez, mais vous n'y tenez pas : la forme en liste fait disparaître tout le problème, et un problème qui disparaît vaut mieux qu'un problème résolu.

## En résumé

- Utilisez la forme en liste de `system`, sauf si vous invoquez délibérément le shell.
- Vérifiez toujours la valeur de retour, et décodez-la : -1 signifie impossible de démarrer, les bits de poids faible un signal, l'octet de poids fort le statut de sortie.
- Enveloppez la vérification une fois et appelez l'enveloppe partout.
- Pour capturer la sortie, ouvrez un tube avec une liste, et vérifiez `close`.
- N'essayez pas de vous en sortir par le quoting de la forme en chaîne.

Rien de tout cela n'est astucieux. C'est ce que dit `perldoc -f system` depuis vingt ans. Seulement, la mauvaise méthode tient en une ligne et la bonne en cinq, et cinq perdent contre une jusqu'à la première fois qu'un nom de fichier contient une espace.

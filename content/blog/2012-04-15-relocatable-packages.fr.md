+++
date = 2012-04-15
description = "Les programmes Unix cassent quand on les déplace, parce que les chemins d'installation sont figés à la compilation. Liez avec $ORIGIN, trouvez votre propre chemin au démarrage, et installer devient copier."
slug = "relocatable-packages"
title = "Un logiciel ne devrait pas se soucier de l'endroit où il est installé"

[taxonomies]
tags = ["linux", "programmation", "opinion"]
+++

Prenez un programme conçu pour vivre dans `/usr` et copiez-le dans `/opt/myapp`. Sous Unix, le plus souvent, il casse. Il ne trouve plus ses bibliothèques partagées, ni sa configuration, ni ses fichiers de données, ni ses greffons, parce que chacun de ces chemins a été figé dans le binaire à la compilation, sous forme de chaîne absolue. C'est si normal sous Unix que nous avons cessé de remarquer qu'il s'agit d'un défaut. C'en est un, et il a toujours été corrigible.

## Ce qui est figé

Un build typique code en dur trois sortes d'emplacements. Le chemin de recherche des bibliothèques : où l'éditeur de liens dynamique cherche les fichiers `.so` dont le programme a besoin. Le préfixe de données : où le programme cherche ses icônes, ses traductions, ses modèles et ses fichiers d'aide. Le chemin de configuration : où il lit ses réglages. Configurez avec `--prefix=/usr` et les trois deviennent des chaînes littérales à l'intérieur de l'exécutable.

Déplacez l'exécutable et chacune de ces chaînes est fausse. Le programme n'a pas été installé ; il a été soudé.

## Le chemin des bibliothèques : `$ORIGIN`

L'éditeur de liens dynamique prend en charge la relocalisation depuis longtemps, et la plupart des gens ne s'en sont jamais servi. Quand un binaire est lié avec un rpath, l'éditeur de liens cherche les bibliothèques dans ce chemin. Le rpath peut contenir le jeton `$ORIGIN`, que l'éditeur de liens remplace à l'exécution par le répertoire où se trouve l'exécutable lui-même :

```bash
gcc -o myapp main.o -L./lib -lmylib -Wl,-rpath,'$ORIGIN/../lib'
```

Désormais le binaire trouve `lib/libmylib.so` relativement à son propre emplacement, quel qu'il soit. Mettez l'arborescence dans `/usr`, dans `/opt`, dans votre répertoire personnel, sur une clé USB : les bibliothèques sont trouvées. Les apostrophes comptent, pour que le shell n'essaie pas d'étendre lui-même `$ORIGIN`. Vous pouvez inspecter ce qu'un binaire porte avec :

```bash
readelf -d myapp | grep -i rpath
```

## Le chemin des données : se trouver soi-même à l'exécution

Pour tout le reste, le programme doit calculer son préfixe au lieu de le supposer. Sous Linux, le chemin de l'exécutable est disponible via `/proc` :

```c
char exe[PATH_MAX];
ssize_t n = readlink("/proc/self/exe", exe, sizeof(exe) - 1);
exe[n] = '\0';
/* dirname(exe) is bin/, so the prefix is one level up */
```

À partir de là, `share/`, `etc/` et `lib/` sont des chemins relatifs. Toute l'arborescence devient une unité autonome qui fonctionne de n'importe où. Les programmes Windows et macOS font cela depuis toujours, ce qui explique qu'une application y soit un dossier que l'on peut glisser ; les programmes Unix auraient pu le faire depuis le début et ont surtout choisi de ne pas le faire.

Il y a un détail de portabilité : `/proc/self/exe` est propre à Linux. Sur d'autres systèmes il existe des équivalents, et `argv[0]` plus `PATH` est le dernier recours. Une petite fonction au démarrage du programme règle tout cela une fois pour toutes.

## Pourquoi Unix s'y est opposé

Le Filesystem Hierarchy Standard a été conçu pour un autre problème. Il voulait que chaque binaire soit dans `/usr/bin`, chaque bibliothèque dans `/usr/lib`, chaque fichier de configuration dans `/etc`, afin qu'un administrateur système puisse tout trouver sans savoir de quel paquet cela venait, partager `/usr` en lecture seule entre des machines, et placer `/var` sur un disque qui pouvait se remplir sans faire tomber le système. C'étaient de bons objectifs pour une machine multi-utilisateur avec un seul administrateur et un petit nombre de paquets, tous installés depuis une seule source.

**La hiérarchie a été optimisée pour la vue qu'a l'administrateur de la machine, au prix de l'indépendance du programme vis-à-vis d'elle.** Une fois un paquet dispersé dans six répertoires, il ne peut fonctionner que dans exactement cette configuration, et le gestionnaire de paquets devient la seule chose qui sache le réassembler. Cela va tant qu'il y a un seul gestionnaire de paquets et que tout passe par lui. Cela cesse d'aller dès l'instant où l'on veut deux versions d'une même chose, ou une version que la distribution ne fournit pas, ou remettre un programme à quelqu'un comme une chose unique.

## Ce qui est venu ensuite

La pression n'a pas disparu, et les réponses apparues plus tard sont toutes des formes de relocalisation. Les bundles d'applications autonomes pour Linux, toute une arborescence dans un seul fichier qui se monte lui-même et s'exécute d'où qu'il soit, sont `$ORIGIN` plus un préfixe d'exécution poussés jusqu'à leur conclusion. Les gestionnaires de paquets fonctionnels, qui installent chaque paquet dans son propre répertoire à nom haché et jamais dans `/usr`, sont la même idée vue de l'autre côté : rien n'est jamais à un emplacement connu, donc tout doit localiser ce dont il a besoin par référence plutôt que par convention. Les conteneurs renoncent entièrement à la question et livrent tout le système de fichiers.

Chacun d'eux existe parce que la décision d'origine, qu'un programme puisse supposer où il vit, était mauvaise, et que la correction est bon marché. Liez avec `$ORIGIN`. Trouvez votre propre chemin au démarrage. N'écrivez jamais de chemin absolu dans un binaire. Un programme qui fait ces trois choses s'installe en étant copié, se désinstalle en étant supprimé, et s'exécute en autant de versions côte à côte que vous voulez en garder. C'est ce que « installer » était censé signifier.

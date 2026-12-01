+++
date = 2026-03-29
description = "io_uring remplace l'appel système par opération par des tampons circulaires en mémoire partagée, et l'emporte sur IOCP et RIO de Windows pour les nouveaux serveurs, bases de données et moteurs de stockage."
slug = "io-uring-vs-windows"
title = "Linux io_uring contre les E/S de Windows : une comparaison technique"

[taxonomies]
tags = ["linux", "windows", "performance"]
+++

## L'état des E/S asynchrones

Les serveurs hautes performances, les bases de données et les moteurs de stockage se heurtent tous au même goulot d'étranglement : comment effectuer des quantités massives d'E/S sans se noyer sous le surcoût des appels système. Linux et Windows ont adopté des approches fondamentalement différentes de ce problème, et l'écart s'est considérablement creusé depuis que Linux 5.1 a introduit io_uring en 2019.

## Qu'est-ce qu'io_uring ?

io_uring est une interface du noyau Linux pour les E/S asynchrones, construite autour de deux tampons circulaires sans verrou partagés entre l'espace utilisateur et le noyau : une file de soumission (SQ) et une file de complétion (CQ). L'application pousse ses requêtes d'E/S dans la SQ, et le noyau dépose les résultats dans la CQ, le tout sans appel système sur le chemin critique.

Propriétés clés :

* **Soumission sans copie** : les requêtes sont écrites directement en mémoire partagée. Aucune enveloppe `syscall` n'est nécessaire par opération une fois les anneaux configurés.
* **Traitement par lots** : un seul appel `io_uring_enter()` peut soumettre des centaines d'opérations et récupérer les complétions en même temps.
* **Mode d'interrogation (polling)** : pour les charges NVMe à latence ultra-faible, le noyau peut interroger les complétions en attente active, ce qui supprime entièrement le surcoût des interruptions.
* **Tampons et descripteurs de fichiers enregistrés** : préenregistrer les ressources supprime les recherches répétées dans le noyau et gagne des microsecondes par opération.
* **Opérations chaînées** : des chaînes d'opérations d'E/S dépendantes peuvent être soumises comme une seule unité, exécutées en séquence par le noyau.
* **Anneaux de taille fixe, préalloués** : aucune allocation sur le chemin critique.

## Les mécanismes d'E/S asynchrones de Windows

Windows offre plusieurs mécanismes d'E/S asynchrones qui se recoupent, chacun issu d'une époque différente :

### Ports de complétion d'E/S (IOCP)

IOCP, introduit dans Windows NT 3.5 (1994), est le principal mécanisme d'E/S asynchrones hautes performances de Windows. Une application crée un port de complétion, y associe des descripteurs de fichiers, émet des opérations d'E/S « overlapped » et retire les complétions du port.

* Conscient des pools de threads : le noyau limite la concurrence pour éviter les tempêtes de changements de contexte.
* Bien intégré à Winsock pour les E/S réseau.
* Chaque opération d'E/S est un appel système. Il n'y a ni traitement par lots ni raccourci par mémoire partagée.

### E/S chevauchées (Overlapped I/O)

Le fondement d'IOCP. Chaque appel d'E/S prend une structure `OVERLAPPED` et se termine de façon asynchrone. La notification de complétion passe par IOCP, des objets événement ou une attente alertable (APC). Le surcoût d'un appel système par opération demeure.

### E/S enregistrées (RIO)

Introduit dans Windows 8 / Server 2012, RIO est la tentative de Microsoft d'offrir un chemin d'E/S réseau plus performant. Il préenregistre les tampons et utilise des files de soumission et de complétion, conceptuellement proches d'io_uring mais limitées aux sockets réseau. RIO n'a jamais été largement adopté et ne sert guère en dehors d'applications spécialisées de trading financier.

## Comparaison point par point

### Surcoût des appels système

C'est là qu'io_uring l'emporte nettement. IOCP exige un appel système par opération d'E/S émise et un par complétion retirée. io_uring peut soumettre et récupérer des milliers d'opérations sans aucun appel système grâce au mode d'interrogation en mémoire partagée, ou au plus un appel `io_uring_enter()` pour un lot entier. Sur des charges de millions de petites opérations d'E/S par seconde, cette seule différence peut représenter un débit supérieur de 30 à 50 %.

### Généralité

io_uring prend en charge pratiquement toutes les opérations d'E/S que le noyau offre : read, write, fsync, poll, accept, connect, send, recv, openat, close, statx, rename, unlink, mkdir, et bien d'autres. Il est devenu de fait une interface générale d'appels système asynchrones.

IOCP est conçu avant tout pour les E/S de fichiers et de sockets. RIO ne concerne que les sockets. Windows n'a aucun équivalent de la capacité d'io_uring à effectuer des opérations arbitraires sur le système de fichiers de façon asynchrone par une interface unifiée.

### Gestion des tampons

io_uring permet de préenregistrer des tampons fixes que le noyau ne mappe qu'une fois. Les groupes de tampons fournis permettent au noyau de choisir des tampons pour le compte de l'application, ce qui élimine un aller-retour pour les opérations de réception.

IOCP exige d'épingler les pages pour chaque opération chevauchée. RIO préenregistre les tampons, mais seulement pour les E/S réseau. Windows n'a aucun équivalent des groupes de tampons fournis d'io_uring pour les E/S de fichiers.

### Contournement du noyau et interrogation

Le mode SQPOLL d'io_uring lance un thread noyau qui interroge en continu la file de soumission, de sorte que l'application n'entre plus jamais dans le noyau en régime établi. Combiné au mode interrogé de NVMe, il atteint des latences proches du contournement du noyau de type SPDK sans renoncer à la sûreté des E/S médiées par le noyau.

Windows n'a pas d'équivalent. Le plus proche est un framework de pilotes en mode utilisateur (UMDF) ou un pilote noyau sur mesure, tous deux beaucoup plus complexes à développer et à déployer.

### Opérations liées et dépendantes

io_uring prend en charge le chaînage d'opérations : lire un fichier, puis écrire sur un socket, puis fsync, le tout soumis comme une seule chaîne liée. Le noyau les exécute dans l'ordre sans revenir en espace utilisateur entre les étapes.

IOCP n'a pas d'équivalent. Chaque opération dépendante doit être soumise depuis l'espace utilisateur après la fin de la précédente, ce qui ajoute un aller-retour par maillon de la chaîne.

### Maturité et écosystème

IOCP a 30 ans de production. Il est bien compris, bien documenté et profondément intégré à l'écosystème Windows (.NET, Win32, Winsock). Pratiquement toutes les applications serveur Windows l'utilisent. Les outils de débogage et de profilage (ETW, xperf, WPA) sont matures.

io_uring est plus jeune (2019) et est passé par plusieurs itérations de durcissement de la sécurité. Les premières versions du noyau comptaient des CVE liées à io_uring, et certaines distributions (notamment les noyaux de production de Google et d'anciennes versions des profils seccomp de Docker) l'ont désactivé complètement pendant un temps. L'API s'est considérablement stabilisée depuis Linux 5.15+, et de grands projets (PostgreSQL, RocksDB, NGINX, Tokio, liburing) l'utilisent désormais en production.

## Avantages d'io_uring sur les E/S de Windows

* **Surcoût par opération considérablement plus faible** grâce aux tampons circulaires en mémoire partagée et à la soumission par lots.
* **Interface unifiée** pour tous les types d'E/S (fichiers, réseau, métadonnées du système de fichiers) au lieu d'un mécanisme distinct pour chacun.
* **Interrogation côté noyau** qui élimine entièrement le surcoût des appels système pour les charges sensibles à la latence.
* **Chaînage d'opérations** qui réduit les allers-retours pour les séquences d'E/S en plusieurs étapes.
* **Groupes de tampons fournis** qui laissent le noyau gérer les tampons de réception, ce qui simplifie le code de l'application et réduit le gaspillage de mémoire.
* **Évolution rapide** : de nouvelles opérations et optimisations s'ajoutent à chaque version du noyau.
* **Code ouvert** : chacun peut lire, auditer et contribuer à l'implémentation.

## Avantages des E/S de Windows sur io_uring

* **Des décennies de stabilité** : l'API d'IOCP est figée depuis 30 ans. Aucune mauvaise surprise de rupture.
* **Intégration aux pools de threads** : la limitation de concurrence intégrée d'IOCP rend plus difficile l'écriture d'un serveur qui fond sous la charge.
* **Documentation et outillage supérieurs** : la documentation d'IOCP chez Microsoft, le traçage ETW et l'analyse WPA sont soignés.
* **Pas de maladies de jeunesse en sécurité** : la surface d'attaque d'IOCP a été durcie pendant trois décennies, tandis qu'io_uring accumule encore des correctifs de CVE.
* **RIO pour les cas de niche** : pour les charges purement réseau, RIO offre une partie des avantages d'io_uring sans sa complexité.
* **Prise en charge plus large des langages** : les E/S asynchrones de C#/.NET sont construites directement sur IOCP, ce qui rend les E/S performantes accessibles sans gérer à la main des tampons circulaires.

## Inconvénients d'io_uring

* **Complexité** : l'API est puissante mais vaste. Un usage correct exige de comprendre la sémantique des tampons circulaires, l'ordonnancement de la mémoire et les drapeaux des entrées de la file de soumission (SQE). Des bibliothèques comme liburing aident, mais l'abstraction est intrinsèquement plus complexe que « appelez ReadFile avec OVERLAPPED ».
* **Historique de sécurité** : io_uring a été une source récurrente de vulnérabilités d'élévation de privilèges. La vaste surface d'attaque dans le noyau reste une préoccupation.
* **Sensibilité à la version du noyau** : les fonctionnalités et les correctifs varient fortement d'une version du noyau à l'autre. Une application visant io_uring doit soit exiger un noyau récent, soit prévoir des chemins de repli.
* **Difficulté de débogage** : tracer les E/S à travers des tampons circulaires en mémoire partagée est plus difficile que tracer des appels système. Le strace standard ne capture pas par défaut les opérations io_uring.

## Inconvénients des E/S de Windows

* **Surcoût d'un appel système par opération** : la limite architecturale fondamentale. Aucune optimisation ne peut égaler un chemin sans appel système.
* **Surface d'API fragmentée** : IOCP, RIO, les E/S chevauchées et les APC sont des mécanismes distincts à la sémantique différente, source de confusion et de bogues.
* **Pas de vraies opérations asynchrones sur les métadonnées du système de fichiers** : des opérations comme rename, delete et stat sont synchrones sous Windows. Les applications qui ont besoin d'opérations de métadonnées asynchrones doivent recourir à des pools de threads, ce qui défait l'objectif.
* **Stagnation de RIO** : l'API de Microsoft la plus proche d'io_uring n'a connu qu'un développement minimal depuis son introduction et reste limitée au réseau.
* **Code fermé** : impossible à auditer, à déboguer au niveau du noyau ou à corriger sans l'intervention de Microsoft.

## En résumé

io_uring représente un bond générationnel dans la conception des interfaces d'E/S. Il s'attaque à l'inefficacité fondamentale qui affectait tous les modèles d'E/S asynchrones précédents, l'appel système par opération, et la remplace par une communication en mémoire partagée capable d'atteindre des millions d'IOPS pour un coût processeur minimal.

L'IOCP de Windows reste compétent et éprouvé, mais son architecture montre son âge. Microsoft n'a pas livré d'interface d'E/S moderne comparable, et RIO fut un demi-pas qui n'a jamais atteint son potentiel.

Pour les nouveaux systèmes hautes performances (bases de données, moteurs de stockage, proxys, systèmes de messagerie), io_uring sous Linux est le net vainqueur technique. L'écart de performance n'est pas marginal ; il est architectural. Les applications qui avaient auparavant besoin de frameworks de contournement du noyau comme DPDK ou SPDK peuvent désormais atteindre des performances comparables avec io_uring tout en restant dans le chemin d'E/S standard du noyau.

La volonté du noyau Linux de repenser des interfaces fondamentales, même au prix d'une complexité à court terme et de maladies de jeunesse en sécurité, a produit un sous-système d'E/S mesurablement supérieur. Windows, contraint par des décennies d'engagements de compatibilité ascendante et par une culture de développement du noyau plus conservatrice, a pris du retard sur ce terrain.

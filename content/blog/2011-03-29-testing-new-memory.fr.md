+++
date = 2011-03-29
description = "La RAM neuve est défectueuse plus souvent qu'on ne le croit, et les symptômes ressemblent à tout sauf à de la mémoire. Un contrôle en deux étapes : d'abord memtest86+, puis une compilation du noyau qui charge tous les cœurs."
slug = "testing-new-memory"
title = "Procédures de test pour une installation de mémoire neuve"

[taxonomies]
tags = ["matériel", "linux", "mémoire"]
+++

Quand vous achetez un nouvel ordinateur, ou que vous en recevez un dont vous ne connaissez pas la qualité de
la mémoire, ou quand vous achetez, mettez à niveau ou ajoutez de la mémoire, vous devriez la tester avant de
vous en servir simplement. La raison est assez subtile. Selon toute probabilité, la mémoire fonctionnera ou ne
fonctionnera pas, et si la machine marche, ce sera un bon indice que la mémoire marche bien. Mais dans
quelques cas, votre machine peut présenter un comportement vraiment étrange. Des programmes qui plantent, des
gels de la machine, des plantages du noyau et autres joyeusetés. Dans ce cas, qui peut survenir quelque temps
après la mise à niveau, vous risquez de ne pas relier les symptômes à des problèmes de mémoire matérielle et
de les attribuer à d'autres facteurs, comme des mises à jour du système, des installations de pilotes ou des
pannes de périphériques. Cela peut vous entraîner, comme cela m'a entraîné, dans des chasses à l'oie sauvage
après des non-problèmes, qui vous rendront certainement fou ou vous pousseront à écrire des articles de blog à
4 heures du matin. Que suggère-je donc ? Une procédure simple et brève en 2 étapes, à exécuter lorsqu'on
utilise de la mémoire neuve, afin d'être sûr que cette mémoire est fonctionnelle et bien configurée. Cela peut
aussi vous faire économiser de l'argent, car d'après mon expérience la probabilité d'acheter de la mémoire
défectueuse est très élevée (au moins 15 % selon mes statistiques).

**La première phase consiste à lancer l'omniprésent memtest86+.** On le trouve dans le menu de démarrage de la plupart des distributions linux actuelles. Ce test dure un certain temps, et de longues années d'usage m'ont donné une statistique solide : si memtest ne trouve pas de problème dans votre mémoire pendant les 30 premières secondes, il n'en trouvera pas dans les 30 heures suivantes. Mais là encore, ce n'est qu'une statistique, n'hésitez pas à le laisser tourner aussi longtemps que vous voulez. Si memtest échoue, renvoyez les barrettes au fabricant et obtenez-en de nouvelles (si vous pensez que la faute vient des barrettes, voir la note ci-dessous). S'il réussit, vous devez passer à la deuxième phase, qui consiste à configurer correctement la mémoire.

Une fois la mémoire installée, ouvrez la configuration du BIOS et regardez comment elle est configurée.
Comment ses paramètres (la vitesse et 4 autres nombres) sont-ils réglés ? En automatique ou en manuel ?
Avez-vous des bancs de mémoire hétérogènes ? Si oui, quelle est la vitesse de chacun et quelle est la vitesse
globale de tout le sous-système mémoire ? Pourquoi devriez-vous savoir tout cela, demandez-vous à juste titre.
Eh bien, dans un monde parfait, on achèterait de la mémoire, on la brancherait et le BIOS la configurerait et
l'utiliserait correctement. Hélas, ce n'est pas le monde où nous vivons. En réalité, on achète généralement la
carte mère à la date X et la mémoire de mise à niveau ou neuve à la date Y. Y se situe un ou deux ans après X.
Cela signifie que la mémoire que vous achetez est trop rapide pour votre carte mère. Le BIOS ne devrait-il pas
pouvoir s'en accommoder ? Eh bien, oui et non. Dans beaucoup de cas il y parvient, mais dans certains non, et
croyez-moi, vous ne voulez pas vous retrouver coincé dans ces derniers.

Dans mon cas, j'ai installé de la mémoire DDR2 800 MHz sur une carte Intel standard qui ne s'en est pas plainte, et le BIOS a fait tourner cette mémoire à la vitesse optimale choisie automatiquement, 800 MHz. Il n'y avait aucun problème avec la mémoire, et memtest s'est donc déroulé sans accroc. Simplement, lorsque les 2 cœurs y accédaient ensemble à grande vitesse, ils exerçaient sur elle plus de pression que memtest, et des défauts de mémoire se sont mis à apparaître.

**Le second test consiste simplement à voir si la mémoire fonctionne correctement avec plusieurs cœurs.** Cette phase peut aussi servir à « overclocker » votre RAM et à vous assurer que vous ne subirez pas d'effets secondaires bizarres de cet overclocking. Dans cette phase, nous testons la mémoire en pratique avec les N cœurs. J'ai trouvé que le meilleur moyen est de compiler le noyau Linux sur la machine avec `make -j N`, où N est le nombre de vos cœurs. Chaque fois que j'ai eu des problèmes de mémoire, cette compilation plantait de façon spectaculaire et en des endroits aléatoires, ce qui constituait une indication claire de problèmes de RAM.

Si vous voulez en savoir plus sur memtest et le double cœur, consultez [ceci](https://web.archive.org/web/20210726123340/http://forum.canardpc.com/showthread.php?t=53965) et [cela](https://web.archive.org/web/20210726123350/http://forum.canardpc.com/showthread.php?t=55091) sur le forum de discussion de memtest86+. Il semble que memtest86 (par opposition à memtest86+) **ait bien** un support multicœur. Chouette. Le problème est que sur les systèmes Linux, memtest86+ est généralement le seul installé...

Si vous voulez savoir comment compiler un noyau Linux, rendez-vous à [cette](https://web.archive.org/web/20110814201337/http://bobpeers.com/linux/kernel_compiling.php) adresse.

**memtester :** il existe sous Linux un paquet appelé memtester, qui teste la mémoire depuis l'espace
utilisateur. Sous Ubuntu, ce paquet s'appelle simplement `memtester`. Il est développé sur [la page d'accueil
de memtester](http://pyropus.ca/software/memtester/). Je l'ai essayé, c'est un très bon morceau de code, mais
il ne fait pas de test multithread avec affinité de CPU. Il faut le faire soi-même en ligne de commande, en
lançant deux instances de memtester et en les affectant à des CPU différents avec `taskset`. Un autre problème
de memtester est qu'il faut lui indiquer combien de RAM tester, ce qui est très difficile à faire puisqu'on
veut en tester le plus possible. Il faut donc calculer la taille à tester, qui est à peu près
**taille_totale_de_la_ram-(taille_de_l_os+taille_de_tous_les_programmes_en_cours)**, ce qui est difficile à
calculer, et si vous vous trompez, le programme peut échouer puisqu'il verrouille la mémoire qu'il obtient
avec mlock, ce qui exige d'en avoir la permission. Il peut aussi jeter dans le swap les autres programmes que
vous faites tourner à ce moment-là (puisqu'ils ne sont **pas** verrouillés en mémoire).

La compilation du noyau mentionnée plus haut est meilleure à mon avis pour les raisons suivantes : elle utilise tous vos CPU et elle utilise aussi chaque dernier bit de RAM dont vous disposez, puisque le noyau est gros et qu'au cours de la compilation il consomme tout votre cache Linux, c'est-à-dire toute votre mémoire disponible.

**Note :** comme le mentionne la documentation de memtester, si vous trouvez des problèmes avec votre mémoire, ce n'est peut-être pas du tout la faute des barrettes. Cela peut venir de ce que votre carte mère ne fournit pas assez de courant aux barrettes ou au CPU, d'un CPU qui surchauffe, d'un BIOS mal configuré ou d'autres raisons.

N'hésitez pas à laisser des commentaires si vous pensez que je me trompe sur un point ci-dessus, et je promets d'améliorer l'article si vous me convainquez que je pourrais mieux faire...

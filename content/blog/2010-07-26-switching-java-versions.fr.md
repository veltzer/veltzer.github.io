+++
date = 2010-07-26
description = "update-java-alternatives bascule le Java par défaut entre Sun et openjdk sous Debian ou Ubuntu, et --auto revient au mode automatique pour que les nouvelles installations reprennent la main."
slug = "switching-java-versions"
title = "Changer de version de Java sur un système Debian/Ubuntu"

[taxonomies]
tags = ["java", "debian", "linux"]
+++

J'ai récemment rencontré des problèmes avec l'implémentation Java par défaut d'Ubuntu/Debian, openjdk. Plus précisément, avec sa prise en charge de web start (javaws). J'ai constaté que l'implémentation de Sun n'avait pas ce défaut, et elle est disponible dans les sources de paquets habituelles d'Ubuntu/Debian. J'ai installé l'implémentation de Sun et voulu en faire le Java par défaut.

Qu'ai-je donc découvert ?

Pour passer à l'implémentation de Sun :
`sudo update-java-alternatives --set java-6-sun`

Pour revenir à l'implémentation openjdk :
`sudo update-java-alternatives --set java-6-openjdk`

Notez qu'une fois l'une de ces commandes exécutée, vous quittez le mode « auto », ce qui signifie que l'installation d'une nouvelle implémentation de Java ne changera **pas** votre Java par défaut. Si c'est ce que vous voulez, très bien. Sinon, vous pouvez revenir au mode « auto » avec :
`sudo update-java-alternatives --auto`

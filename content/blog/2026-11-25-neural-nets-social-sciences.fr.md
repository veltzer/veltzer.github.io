+++
date = 2026-11-25
description = "Le langage est flou parce que la réalité est floue. L'IA symbolique a combattu le flou et échoué ; les réseaux de neurones l'ont embrassé et ont appris à parler. Les domaines complexes devraient faire de même."
slug = "neural-nets-social-sciences"
title = "Ce que les réseaux de neurones peuvent enseigner aux sciences sociales"

[taxonomies]
tags = ["science", "épistémologie", "philosophie", "droit", "économie", "psychologie"]
+++

Les juristes passent leur carrière à se battre sur des mots. Où passe exactement la frontière entre le meurtre et l'homicide involontaire ? Entre l'homicide involontaire et l'accident ? Tous les systèmes juridiques ont tenté de cerner ces mots, et tous continuent d'en débattre.

Les spécialistes des sciences sociales vous raconteront la même histoire à propos de leur discipline. Les mots sont flous. Les définitions ne collent jamais tout à fait. Demandez à dix sociologues de définir la « classe » ou à dix psychologues de définir l'« intelligence », et vous obtiendrez dix réponses.

La réaction habituelle est d'y voir un défaut, qu'il faudrait corriger par des définitions plus nettes. Je pense que c'est l'inverse. **Le langage est flou parce que la réalité est floue.** Et la meilleure preuve vient d'un endroit inattendu : l'histoire de l'intelligence artificielle.

## Deux sortes d'IA

Pendant des décennies, la recherche en IA a parié sur la logique. L'IA symbolique représentait la connaissance sous forme de règles et de définitions nettes : un chat est un mammifère, un mammifère est un animal, si X alors Y. Les systèmes experts encodaient à la main des milliers de règles de ce genre. Ils fonctionnaient dans des domaines étroits et s'effondraient dès que le monde sortait du manuel de règles. Personne n'a jamais réussi à écrire les règles du langage ordinaire.

Les réseaux de neurones ont pris la route inverse. On ne dit jamais à un réseau de neurones ce que « chat » signifie. Il voit des millions d'exemples et apprend où se situe « chat » par rapport à tout le reste. Les [plongements de mots](@/blog/2026-09-11-embeddings-and-arbitrary-signs.md) transforment chaque mot en un point d'un espace à des centaines de dimensions, et le sens devient affaire de distance et de direction. « Chat » est proche de « chien » et de « chaton », loin de « théorème », et les frontières entre les régions sont douces.

La seconde approche l'a emporté, nettement. Les modèles de langage d'aujourd'hui en sont issus. Ils ont réussi non pas malgré leur flou, mais grâce à lui. **Ils sont flous par conception, et c'est précisément ce qui leur permet de traiter le langage.**

## Le principe : la complexité tranche

Cela ne veut pas dire que la logique est inutile. Les équations précises fonctionnent à merveille là où le monde est précis. La physique traite quelques sortes de parties qui se comportent chaque fois de la même façon, et les équations de Maxwell les décrivent exactement.

La ligne de partage ne passe pas entre sciences « dures » et « molles ». Elle passe entre systèmes simples et systèmes complexes. La biologie le montre déjà : il n'existe pas de définition consensuelle de l'« espèce ». Les lions et les tigres peuvent se croiser, les bactéries échangent librement des gènes, et les biologistes travaillent donc avec plusieurs concepts d'espèce qui se recoupent. Les esprits et les sociétés sont plus complexes encore : des milliards de parties en interaction, dont aucune ne se répète exactement.

Dans un système complexe, toute règle exacte exige une exception, et l'exception en exige une autre. Si l'on s'obstinait à vouloir des lois, il en faudrait des milliards. Le langage a évolué pour décrire ce monde, il en a donc hérité le flou. **Des outils exacts pour les systèmes simples, des outils flous pour les systèmes complexes.** C'est pourquoi il nous faut des réseaux de neurones pour le langage : le langage est complexe.

Le principe général est donc le suivant : **dans les domaines complexes, il faut accepter et embrasser le flou.** Définir les choses par des exemples représentatifs et des statistiques fiables, non par des définitions toujours plus aiguisées. Tout le reste de ce billet n'est que cette idée appliquée.

## Le principe en pratique

Quelques exemples rendent le principe concret. Chacun est la même idée vue depuis un autre domaine.

### Le droit

Raffiner les définitions juridiques est une partie perdue d'avance, car chaque nouvelle définition crée de nouveaux cas limites. La common law fonctionne déjà dans l'autre sens. Les juges raisonnent à partir de précédents, plaçant une affaire nouvelle près des affaires passées qui lui ressemblent, tout comme un réseau de neurones place une nouvelle entrée près de ses exemples d'entraînement. La « négligence » n'est pas une formule. C'est le nuage de tous les cas jugés négligents.

### L'économie

L'économie a emprunté les outils de la physique, équations précises, équilibre et agents rationnels, pour un système aussi complexe que n'importe quel autre. Les modèles dominants ont raté 2008. Des modèles fondés sur les régularités prédiraient peut-être mieux. Peut-être pas : les données sont peut-être insuffisantes, et les économies se répètent rarement dans les mêmes conditions. Mais les équations propres n'ont pas gagné le bénéfice du doute.

### La politique

L'ONU négocie une convention générale sur le terrorisme depuis les années 1990 et n'a toujours pas de définition acceptée. Le combat autour de l'étiquette est un combat par procuration. Ce qui compte, c'est qui fait quoi à qui, et juger des actes concrets au cas par cas règle plus de choses que n'importe quelle définition.

### La psychiatrie

Le DSM range les patients dans des catégories de type oui ou non, mais les symptômes réels viennent par degrés. Le domaine dérive de lui-même vers le principe. En 2013, le DSM-5 a fusionné plusieurs diagnostics en un unique spectre de l'autisme, et des cadres plus récents comme HiTOP notent les symptômes sur des dimensions continues.

## Le piège : des exemples représentatifs

Définir par des exemples a une faiblesse, que les réseaux de neurones montrent clairement. Un modèle entraîné sur des données biaisées apprend un concept biaisé. Un débat public nourri d'anecdotes choisies sélectivement fait la même chose.

Les exemples doivent donc être représentatifs, sans quoi on travaille avec des statistiques fiables. C'est la même règle pour le droit, pour la politique et pour tout le reste. Le combat ne disparaît pas. Il se déplace de « quelle est la bonne définition ? » vers « quels cas comptent, et forment-ils un échantillon équitable ? ». C'est une meilleure question, car on peut effectivement y répondre avec des preuves.

## Embrasser le flou

La leçon que les réseaux de neurones donnent aux sciences sociales est simple. Le flou du langage n'est pas un bogue à éliminer par l'ingénierie. C'est un reflet fidèle d'un monde complexe.

Cessez de raffiner les définitions dans l'espoir que la prochaine sera enfin exacte. Dans les domaines complexes, définissez les choses par de bons exemples représentatifs et par des statistiques fiables. Utilisez les équations là où le monde est simple, et acceptez le flou là où il ne l'est pas.

L'IA n'a pas inventé cette vérité. Les juristes, les psychiatres et quiconque a débattu de politique l'ont toujours sentie. Ce que l'IA a fait, c'est mener l'expérience : les systèmes qui ont combattu le flou ont échoué, et les systèmes qui l'ont embrassé ont appris à parler.

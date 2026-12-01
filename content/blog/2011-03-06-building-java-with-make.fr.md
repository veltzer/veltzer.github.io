+++
date = 2011-03-06
description = "Un Makefile de quinze lignes construit du Java avec compilation incrémentale et jar exécutable, sans XML Ant. À moins qu'un gros arbre de dépendances n'exige son propre outil, make est plus simple."
slug = "building-java-with-make"
title = "Construire du Java avec un Makefile plutôt qu'avec Ant"

[taxonomies]
tags = ["programmation", "java"]
+++

Chaque projet Java que je croise vient avec un `build.xml`, et chaque `build.xml` est fait de plusieurs centaines de lignes de XML qui font ce que fait un Makefile de quinze lignes pour tous les autres langages de la machine. Je construis mon Java avec `make`. Voici comment, et voici le compte rendu honnête de ce que l'on y gagne et de ce que l'on y perd.

## Le Makefile

La disposition est la disposition classique : les sources sous `src/`, les classes compilées sous `build/`, et un jar comme produit.

```makefile
JAVAC := javac
JAR := jar
JAVAC_FLAGS := -Xlint:all -encoding UTF-8

SRC_DIR := src
BUILD_DIR := build
JAR_FILE := myapp.jar
MAIN_CLASS := com.example.Main

SOURCES := $(shell find $(SRC_DIR) -name '*.java')
CLASSES := $(patsubst $(SRC_DIR)/%.java,$(BUILD_DIR)/%.class,$(SOURCES))

.PHONY: all clean run

all: $(JAR_FILE)

$(BUILD_DIR)/%.class: $(SRC_DIR)/%.java
	@mkdir -p $(BUILD_DIR)
	$(JAVAC) $(JAVAC_FLAGS) -d $(BUILD_DIR) -cp $(BUILD_DIR):$(SRC_DIR) $<

$(JAR_FILE): $(CLASSES)
	$(JAR) cfe $@ $(MAIN_CLASS) -C $(BUILD_DIR) .

run: $(JAR_FILE)
	java -jar $(JAR_FILE)

clean:
	rm -rf $(BUILD_DIR) $(JAR_FILE)
```

La règle de motif associe chaque source à son fichier de classe, si bien que `make` ne compile que les sources modifiées. L'argument `-cp` inclut à la fois le répertoire de build (pour les classes déjà compilées) et le répertoire des sources (pour que `javac` trouve les sources des classes pas encore compilées). La règle du jar utilise `-e` pour fixer le point d'entrée dans le manifeste, de sorte que le résultat se lance avec `java -jar`.

Si vous avez des jars tiers, mettez-les dans `lib/` et ajoutez-les au classpath :

```makefile
LIBS := $(wildcard lib/*.jar)
CLASSPATH := $(BUILD_DIR):$(SRC_DIR):$(subst $(eval) ,:,$(LIBS))
```

et utilisez `-cp $(CLASSPATH)` dans la règle de compilation.

## Ce que l'on y gagne

**Un seul outil pour tout.** Un projet n'est que rarement uniquement du Java. Il y a une bibliothèque C avec une enveloppe JNI, un script Python qui génère un fichier source, un manuel LaTeX, un script shell qui empaquette la version. Ant connaît Java. `make` connaît les fichiers et les commandes, ce qui est ce que tout cela est. Le même `make all` construit l'arbre entier, et les dépendances entre les parties Java et non Java s'expriment dans le même langage que les dépendances internes à chacune.

**De vraies dépendances.** Un Makefile est un graphe de dépendances et rien d'autre. Les cibles d'Ant sont une liste d'étapes à exécuter ; sa notion de ce qui est à jour est ce que chaque tâche se trouve implémenter, et la réponse de la tâche `javac` est de comparer les horodatages des sources et des classes pour les fichiers qu'on lui donne. `make` fait la même comparaison, mais il la fait pour chaque règle, y compris celles que vous avez écrites pour les sources générées et l'empaquetage, de façon uniforme, et il vous permet de dire que le jar dépend du modèle de manifeste et que le modèle de manifeste dépend du fichier de version.

**Pas de XML.** Ce n'est pas une plainte esthétique. Une description de build est du code, et XML est un mauvais langage pour du code : verbeux, difficile à comparer, et sans moyen de rien calculer sans passer par un plugin. Un Makefile a des variables, des fonctions, des règles de motif et le shell.

**Il est déjà là.** Toute machine Unix a `make`. Personne n'a à installer un outil de build pour construire le projet.

## Ce que l'on y perd

**La compilation incrémentale n'est pas ce qu'elle paraît.** La règle de motif recompile une source modifiée, mais les classes Java dépendent d'autres classes de façons que le système de fichiers ne montre pas. Changez une constante dans `A.java` et `B.class`, qui avait inséré cette constante en ligne, est maintenant fausse, et `make` n'en sait rien puisque `B.java` n'a pas changé. Ant a exactement le même problème et le cache tout aussi mal. Dans les deux cas, le vrai remède est `make clean` avant un build de livraison, et `javac` sur l'ensemble des sources pour toute modification touchant aux interfaces. Pour un projet de taille ordinaire, la compilation complète prend quelques secondes ; la règle incrémentale est donc une commodité pendant le développement, et non quelque chose à qui se fier.

**La gestion du classpath est manuelle.** Les éléments `<path>` et `<fileset>` d'Ant, puis Ivy et Maven, gèrent les collections de jars pour vous. Avec `make`, vous les listez, comme ci-dessus, et vous résolvez vous-même leurs dépendances. Pour un projet avec trois jars dans `lib/`, c'est trivial. Pour un projet avec quarante dépendances transitives, c'est un vrai coût, et c'est le plus solide argument en faveur des outils propres à Java.

**Les gens de Java ne s'y attendent pas.** Un contributeur qui ouvre le projet et ne trouve ni `build.xml` ni `pom.xml` sera perplexe pendant une minute. Ce n'est qu'une minute, et le Makefile est assez court pour être lu pendant ce temps, mais c'est une vraie friction et je ne prétends pas le contraire.

## Où j'en arrive

Pour un projet essentiellement en Java et doté d'un gros arbre de dépendances, utilisez l'outil que veut cet arbre. Pour tout le reste, et surtout pour tout ce qui mêle Java à d'autres langages, le Makefile est plus simple, plus honnête sur ce qui dépend de quoi, et n'ajoute pas un système de build à la liste de ce qu'un nouveau contributeur doit apprendre. Les quinze lignes ci-dessus ont construit tous les programmes Java que j'ai écrits depuis des années, et le XML ne m'a jamais manqué une seule fois.

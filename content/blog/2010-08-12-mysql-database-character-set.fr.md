+++
date = 2010-08-12
description = "ALTER DATABASE ne change que le jeu de caractères par défaut, pas les tables existantes. Un court script bash exécute plutôt ALTER TABLE CONVERT TO CHARSET sur chaque table."
slug = "mysql-database-character-set"
title = "Changer le jeu de caractères d'une base de données MySQL"

[taxonomies]
tags = ["mysql", "bases-de-données", "linux"]
+++

Il m'arrive souvent d'oublier de fixer à utf8 le jeu de caractères par défaut d'une base de données, et de découvrir tard dans le cycle de développement que beaucoup de mes champs reposent sur des jeux de caractères autres que utf8 (le plus souvent latin1). Je me mets alors à modifier chaque champ à tour de rôle avec `ALTER TABLE [table] MODIFY [field name] [field type] CHARACTER SET [charset]`. Après quelques recherches, j'ai trouvé la syntaxe `ALTER TABLE $TABLE CONVERT TO CHARSET [charset]`, qui convertit tous les champs d'une table vers un jeu de caractères donné. J'ai cherché une syntaxe équivalente pour convertir toute la base et j'ai trouvé `ALTER DATABASE` qui, malheureusement, ne change que le jeu de caractères et la collation par défaut, sans toucher aux tables, champs ou données existants.

Voici donc un script qui répète `ALTER TABLE / CONVERT TO` sur chaque table de votre base :

```bash
#!/bin/bash

# parameters...
USER='[your db user name]'
PASS='[your db password]'
DB='[your db]'
CHARSET='[character set (utf8?)]'
COLLATION='[collation (utf8_unicode_ci?)]'

# here we go...
QUERY="SELECT table_name FROM information_schema.TABLES WHERE table_schema = '$DB';"
TABLES=$(mysql -u $USER --password=$PASS $DB --batch --skip-column-names --execute="$QUERY")
for TABLE in $TABLES; do
        echo "ALTER TABLE $TABLE ......"
        mysql -u $USER --password=$PASS $DB -e "ALTER TABLE $TABLE CONVERT TO CHARSET $CHARSET"
        #mysql -u $USER --password=$PASS $DB -e "ALTER TABLE $TABLE CONVERT TO CHARSET $CHARSET COLLATE $COLLATION"
done
```

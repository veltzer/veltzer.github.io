+++
date = 2026-03-21
description = "MkDocs vide son répertoire de sortie à chaque build, si bien que le HTML, le JS et le CSS statiques placés dans docs/ disparaissent. Gardez-les dans docs_dir et laissez MkDocs les copier."
slug = "mkdocs-github-pages"
title = "MkDocs avec GitHub Pages : une organisation de fichiers qui marche"

[taxonomies]
tags = ["documentation"]
+++

Si vous utilisez MkDocs pour construire un site hébergé sur GitHub Pages, et que vous avez aussi des fichiers statiques (HTML, JS, CSS) qui ne font pas partie du blog, trouver la bonne organisation des fichiers peut être délicat. Voici ce que j'ai appris.

## Le problème

MkDocs **vide** son répertoire de sortie (`site_dir`) à chaque build. Si vous placez vos fichiers statiques directement dans `docs/` (la racine par défaut de GitHub Pages), `mkdocs build` les supprime.

## La solution

Mettez tout dans le répertoire source de MkDocs (`docs_dir`). MkDocs copie tels quels les fichiers qui ne sont pas du Markdown.

Mon `mkdocs.yml` :

```yaml
docs_dir: "blog"
site_dir: "docs"
```

Mon arborescence :

```text
blog/               # MkDocs source (docs_dir)
  index.md          # Blog home page
  about.md
  posts/            # Blog posts (Markdown)
  media.html        # Static HTML page (passed through)
  calendar.html     # Static HTML page (passed through)
  keys.js           # Static JS (passed through)
  data/             # Static data files (passed through)
docs/               # MkDocs output (site_dir) - don't edit manually
```

Au `mkdocs build`, tout ce qui est dans `blog/` se retrouve dans `docs/`. Les fichiers Markdown sont rendus avec le thème. Les fichiers HTML, JS, CSS et autres sont copiés sans changement. GitHub Pages sert `docs/`.

## Points clés

- Ne modifiez jamais à la main les fichiers de `docs/` : ils seront écrasés au build suivant.
- Mettez tous les fichiers statiques dans `blog/`, à côté de votre Markdown.
- Ajoutez un fichier `.nojekyll` dans `blog/` pour empêcher GitHub de lancer Jekyll.
- Référencez les pages statiques dans `nav` sans barre oblique initiale :

```yaml
nav:
  - 'Home': 'index.md'
  - 'Media': 'media.html'
  - 'Calendar': 'calendar.html'
```

Avec un `/` initial, MkDocs traite le chemin comme une URL externe et ne vérifie pas que le fichier existe.

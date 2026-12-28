# CLAUDE.md - Project Guide

## Project Overview

Mark Veltzer's personal website hosted on GitHub Pages at veltzer.org (CNAME). Combines a
blog in four languages (English, Hebrew, Russian, French) and media consumption tracker.
The public Google Calendar page and its API key were removed on 2026-11-25.
The chess game viewer was removed on 2026-11-20: the games are in the myworld app.

## Tech Stack

- **Site generator**: [rssite](https://github.com/veltzer/rssite) — the fleet's own
  static site generator (Rust, crates.io). Templates are
  [Tera](https://keats.github.io/tera/) (Jinja2-like). It replaced zola on
  2026-10-16; `doc/DECISIONS.md` records why, and `doc/SITE_GENERATORS.md`
  compares it with MkDocs, zola and the rest.
- **Build orchestration**: rsconstruct (single binary, configured via `rsconstruct.toml`;
  nothing in it reads `config/`, which holds `project.lua` for `rsmultigit gh
  sync-metadata` and the Tailwind files of `build_collection_css.sh`)
- **Frontend**: HTML5, SCSS, JavaScript (ES9+)
- **Linting**: everything is a processor in `rsconstruct.toml` — oxlint
  (`.oxlintrc.json`, JavaScript), tidy and the Nu Html Checker (`vnu`; both over the rendered HTML in `_site/`, the second against the HTML standard's content rules), biome (`.biome.jsonc`, the CSS
  compiled from `sass/`), ruff, pyrefly (`[tool.pyrefly]` in `pyproject.toml`),
  pytest (`tests/`), shellcheck,
  rumdl (`.rumdl.toml` for prose, `.rumdl.content.toml` for `content/`), taplo, yamllint,
  actionlint, xmllint, a JSON lint of the committed `.json` files, an encoding check, a duplicate-image check, an aspell
  spellcheck of the blog in all four languages (`scripts/spellcheck_{en,he,ru,fr}.sh` against
  the word lists in `.aspell.{en,he,ru,fr}.txt`), and over `data/profiles.yaml` a schema check
  (`iyamlschema`), a parse check (`yaml2json`) and the `profiles` check that the
  files `gen_profiles.py` renders from it are up to date. The films and series, and
  their imdb, Wikidata and Rotten Tomatoes checks, live in My World now
  (myworld.stream) since 2026-11-22
- **Data**: YAML/JSON for media content, Markdown for blog posts

The site used to be built with MkDocs. It is not any more — see *Migration notes* below,
which records the traps that outlived the migration.

## Directory Structure

- `rssite.toml` — the site config: `base_url`, the four `[[languages]]` (en, he, ru, fr) (every
  language is explicit, there is no default; English is only the `fallback_language`
  for the root redirect and the global 404), the `tags` taxonomy (its translations
  inferred from the posts), the `[[publish]]` entry that serves the shared-themes files, and `[extra.nav]`
  which drives the header navigation. Every key is known to the generator; an unknown
  one fails the build
- `i18n/` — `en.toml`, `he.toml`, `ru.toml` and `fr.toml`, the strings `trans()`
  returns plus the Hebrew, Russian and French month names the `date` filter uses
- `content/` — all page and post source
    - `content/blog/<date>-<slug>.en.md` — blog posts, flat (no `YYYY/MM/` nesting),
  sorted by their date prefix. TOML front matter between `+++` lines: `title`,
  `description`, `date`, `slug` and a `[taxonomies]` block with `tags` (see *Blog
  Posts*). A bare `*.md` without a language suffix is an error
    - `content/blog/<date>-<slug>.he.md` — Hebrew translations. The shared file name is
  how rssite pairs a post with its translation; nothing else is needed
    - `content/<page>/_index.{en,he}.md` — the standalone nav pages (about, media, …)
- `data/` — `profiles.yaml`, the source of truth for the profile block (see
  *Important Notes*), and `identity.toml`, generated from it. The YAML names its
  schema in `$schema`, which the build validates against
  `veltzer.github.io/web-schemas`. It came out of the private `../data` repo in
  2026-09 inside a `data/yaml/` directory, with the rest of that data, and moved up
  to `data/` on 2026-11-24 once it was the only file left. The YouTube videos (the reviewed
  ones and the watch history), the Audible library, the podcasts, the
  audio courses, the books read, the concerts, museums and people, the trips, lectures and rallies, the courses taken, and the books lent and study sites moved on to My World (myworld.stream) in 2026-11. The CV that came with them (`cv.yaml`) was a stale copy of the one in the private `../data` repo (`markdown/cv*.md`) and was deleted on 2026-11-24
- `templates/` — Tera templates (`base.html`, `page.html`, `blog.html`, taxonomy pages)
- `sass/style.scss` — compiled to `/style.css` by rssite
- `static/` — copied verbatim to the site root: media plugins, images, data and `vendor/`
  (locally vendored JS libraries); the apps themselves live in `content/<app>/`
- `shared/shared-themes/` — git submodule providing the design tokens. **Run
  `git submodule update --init --recursive` on a fresh clone or the build fails.**
- `scripts/` — `check_post_names.py` (post file names against their `date` and `slug`), `check_hebrew.py` (the Hebrew feeds and share cards carry no untranslated text: the Hebrew posts' title, description and tags, and the built `_site/he/**/atom.xml`; a build step), `check_redirects.py` (checks the
  live site's host redirects and sitemap), `check_indexing.py` (which sitemap pages Google has indexed, through the Search
  Console API with the gcloud login; network, run by hand), `check_profile_links.py` (the profile
  URLs in `profiles.yaml` still resolve; network, run by hand, not part of the build),
  `make_og_images.py` (the two site-wide share cards, drawn by hand, committed), `show_card.py` (shows the share card of a post, file, slug or URL: the `og:` tags as WhatsApp reads them and a mock-up of the preview, from the live site or with `--local` from `_site/`; run by hand), `gen_profiles.py` (About page), data importers,
  `import_cv.py` (builds `static/cv/`, the CV PDFs, from the private `../data` repo's
  `cv_generic` without the phone line; run by hand, the PDFs committed, see `doc/DECISIONS.md`),
  `serve.py`, `make_logo.py` (the logo and the favicon/touch icons drawn from it), `make_word_vectors.py` (the blog search's word vectors), `export_posts_for_ai.py` (mirrors the posts to `~/insync/for_ai/blog` for AI agents
  reading Google Drive; a build step that runs only where that folder exists, via
  `enabled_if_dir_exists`), and the `build_*_dict.sh` / `spellcheck_*.sh` pair behind the aspell
  processors
- `tests/` — pytest suite: the data import scripts, the logo generator against the inline logo in `base.html`, the word-vector
  trimmer, `show_card.py`, `import_cv.py`'s phone-line removal, the Hebrew check
  (`check_hebrew.py`) and `gen_profiles.py --check`
- `.aspell.{en,he,ru,fr}.txt` — the spellcheck word lists; `out/aspell/` holds the compiled
  dictionaries (gitignored build output)
- `_site/` — generated output (gitignored, never edit)
- `doc/` — project notes, decisions and the improvements backlog;
  `doc/TAGS.md` gathers everything about the blog's tags (how they work,
  the decisions, the checks, the open questions);
  `doc/TRANSLATION.md` is the state of the Hebrew translation (what is
  translated, how, and what stays English by decision);
  `doc/BACKEND_SERVICES.md` is the research on adding dynamic features
  (comments, counters, storage, uploads) to a static site, to read before
  adding any; `doc/SHARE_CARDS.md` is the share cards (`og:image`): the
  two kinds, their layout, and why every one carries the portrait;
  `doc/AUDIO.md` is listening to the posts: the options, why the browser's
  own voices were chosen, and how the player works

## Build Commands

- `rsconstruct build` — full build (this is what CI runs; `--verbose` for detail.
  Parallelism comes from `[build] parallel = 0` in `rsconstruct.toml`, not a flag)
- `rsconstruct status` — show build status
- `scripts/serve.py` — serve an already-built `_site/` locally the way Pages will
  (it does not build; run `rsconstruct build` first)

The site is built by rsconstruct's `processor.mass_generator.generic.site`:
`rssite plan` lists every file a build writes with the sources each depends
on, and each becomes a product, so an unchanged site runs rssite zero times,
an edited post rebuilds only the files that list it, and `clean outputs` +
`build` restores the site from cache. rssite also writes the feeds, the
sitemap and the shared-themes files (`[[publish]]`), and reads the commit the colophon
names itself (`git` in the templates). The step it does not do is the
per-post share cards, `scripts/make_post_cards.py` (one 1200x630 `og:image` per post, the author's portrait over the title, centred in the middle square a small preview shows,
written to `_site/images/og/<file stem>.jpg`, never committed). See
`rsconstruct.toml`.

**Never run `rssite build` by hand for a real build — go through the build
system.** `rssite build` alone skips the post cards. `rssite check` is fine at any time:
it renders the whole site twice in memory and reports every broken link,
template or translation without writing anything. The real output is
`_site/`, and only after `rsconstruct build`.

### Prerequisite: rssite

The build runs `rssite`, declared under `[dependencies].cargo` in
`rsconstruct.toml`, so `rsconstruct tool install-deps` installs it from
crates.io (that is what CI does). By hand: `cargo install rssite`. The
templates and `rssite.toml` use `require_translations`,
`infer_translations`, per-language
`locale`/`date_format`, and the `git`, `x_default`, `meta_description`,
`json_ld` and `page.related` context, all of which need rssite 0.1.15 or
later; `[sitemap] pagers = false` (no page 2, 3, ... of a listing in the
sitemap) needs 0.1.25; `author_id` in `rssite.toml` and the `image` key the
blog's `[cascade]` sets (each post's share card, `page.image` in the
templates and `image` in the post's JSON-LD) need 0.1.28; the Hebrew
`author` under `[[languages]]` and Hebrew titles on the tag feeds need 0.1.29;
`highlight_css = false` needs 0.1.31; the content-hash `?h=` that `get_url`
appends to every stylesheet, script and icon (`cachebust`, on by default;
the templates no longer carry a `?v=<commit>`) needs 0.1.32.

## CI and the Workflow File

- **`.github/workflows/build.yml` is deliberately minimal and maintained by
  hand — do not edit it.** It only knows how to ask rsconstruct: checkout,
  caches, download rsconstruct, `tool install machine` + `tool install
  project`, build, status, deploy. Every tool and package the build needs is
  declared outside the workflow: apt packages under `[dependencies].system`
  in `rsconstruct.toml`; Python packages in `pyproject.toml` pinned by
  `uv.lock` (ruff, pyrefly and pytest are in the `dev` dependency group, so
  the lock pins them too; rsconstruct's registry only lists them as python
  tools the processors need on PATH); tools
  a wrapper script shells out to via `required_tools` on the processor; Rust
  tools under `[dependencies].cargo` (that is how rssite is installed); and
  the exact version of the Rust and downloaded tools in `rsconstruct.lock`
  (rssite, biome, oxlint, rumdl, taplo and uv; the Python tools are pinned by
  `uv.lock` instead; the lock also pins `vnu.jar`, the HTML checker, which is
  the one tool that needs a runtime: `java`, installed by apt when the
  machine has none). The site has no Node packages at build time: oxlint and
  biome are single binaries rsconstruct downloads. (Tailwind is the one
  exception, by hand: see `build_collection_css.sh` below.) If
  something cannot be expressed there, the fix belongs in rsconstruct, not
  in the workflow.
- **Do not add infrastructure workarounds (apt retries, timeouts) to the
  workflow or to rsconstruct.** GitHub's runners occasionally sit behind a
  degraded Ubuntu mirror (observed 2026-08-19: ~60 KB/s — slow but
  progressing, so timeouts kill healthy runs and retries do nothing; a
  5-minute step timeout killed a healthy release build the same day). When
  a run is slow or stuck: cancel it (this finalizes its logs, which show
  what it was doing) and re-run — a fresh runner usually lands on a healthy
  mirror path.

## Blog Posts

- One file per post in `content/blog/`, flat, named **`<date>-<slug>.<lang>.md`**:
  `2026-04-28-euthyphro-dilemma.en.md` → `/en/blog/euthyphro-dilemma/`. The date
  prefix makes the folder sort by date; the URL is the `slug` key alone.
- **Every post carries a `slug`**: its short name, at most four lowercase ASCII words
  joined by `-`, chosen by hand (not derived mechanically from the title). The title is
  free to change and touches neither the URL nor the file name. The file name must be
  exactly `<date>-<slug>`; `scripts/check_post_names.py` (the `post_names` processor)
  fails the build otherwise. Changing a slug or a date means `git mv` of both language
  files in one commit plus fixing every `@/blog/<old>.md` link; the old URL then 404s,
  which is accepted for now (no redirects, see *Important Notes*).
- Front matter is TOML between `+++` lines:

```toml
+++
title = "The Euthyphro Dilemma: Why Morality Cannot Come From God"
description = "Is something good because God commands it, or commanded because it is good? Either morality is arbitrary or it is independent of God; there is no third option."
date = 2026-04-28
slug = "euthyphro-dilemma"

[taxonomies]
tags = ["religion", "philosophy", "ethics"]
+++
```

- **Every post has a `description`**: one or two plain-text sentences, ~160
  characters, saying what the post argues. It becomes the meta description,
  `og:description` and the search snippet; without it they fall back to the
  opening text. Posts carry no `updated` key and are not grouped into series,
  both by decision (`doc/DECISIONS.md`).
- **Translations**: add `content/blog/<date>-<slug>.he.md`, the same name as the
  English file. Copy `date` and `slug` verbatim from the English file — they are
  shared keys, and the name check fails on a mismatch.
  Translate the `title`, the `description` and the `tags` (see below); `scripts/check_hebrew.py`
  fails the build when one is left in English. Add the `.ru.md` and the `.fr.md`
  the same way (nothing checks their text for leftover English yet; they are spellchecked). Do not add a
  `lang` key; rssite reads it from the suffix (`.en` / `.he` / `.ru` / `.fr`; a file
  with none of them is an error).
  The language switcher renders itself from the `translations` rssite hands every
  template, so never hand-write cross-links between a post and its translation.
- **Post slugs are shared between languages, deliberately.** `/en/blog/foo/` and
  `/he/blog/foo/` use the same English slug, because the filename is what pairs the
  two files and the `slug` is a shared key. Do not give a Hebrew post its own slug
  or rename the Hebrew file — see `doc/DECISIONS.md` for why. Tag slugs *are* translated; posts are the exception.
- **Tags are translated, and are NOT a shared key.** A Hebrew post carries Hebrew
  tags (`דת`, not `religion`), so `/en/tags/` and `/he/tags/` are disjoint term
  sets. This is safe precisely because the pairing is by filename, not by tag.
- **Tag lists must be in the same order in both languages.** Position N in the
  English list is the translation of position N in the Hebrew list. That is how
  rssite pairs the tags (`infer_translations` on the taxonomy in `rssite.toml`), so a
  tag page's language switcher and hreflang alternates reach the same tag in the other
  language. A pair whose lists differ in length, or a tag that lines up with two
  different counterparts, fails the build.
- Links between posts use the `@/` syntax, resolved against the content root:
  `[text](@/blog/2026-04-28-euthyphro-dilemma.md)`.
- Every post exists in English, Hebrew, Russian and French, and the build enforces it:
  `require_translations = true` in the four `content/blog/_index.*.md` files
  fails on any post without its `.en.md`, `.he.md`, `.ru.md` and `.fr.md` siblings. An
  unpaired post would otherwise lose its language switcher silently, since
  `page.translations` just comes up empty.
- **Russian is the third language**, translated in full on 2026-11-21: every
  post has a `<date>-<slug>.ru.md`, and a new post needs one too. Russian tags
  come from the fixed glossary in `doc/TRANSLATION.md` (each English tag always
  maps to the same Russian one, or the build fails; a new tag gets a glossary
  entry). A new post, in any language, needs no rerun of
  `scripts/make_word_vectors.py`: the browser computes the post vectors from
  `search.json`. A rerun (all languages) only adds the rare words that some
  post uses and the trimmed vectors lack; it is optional and occasional.
- **French is the fourth language**, translated in full on 2026-12-01, the same
  way: every post has a `<date>-<slug>.fr.md`, and a new post needs one too.
  French tags come from the French glossary in `doc/TRANSLATION.md`. The
  semantic search covers French too: French is in the embeddings release
  since 2026-12-02 (`templates/blog.html` would drop the semantic mode for a
  language missing from `static/data/vectors/manifest.json`).

## Coding Conventions

- JavaScript: camelCase, ES9+, oxlint-clean
- Python: ruff- and pyrefly-clean; both run in CI over `scripts/` and `tests/`

## Style Sheets

- `sass/style.scss` is the site stylesheet, compiled by rssite to `/style.css`.
- **Colours, radii, fonts and shadows come from `shared/shared-themes`** (the submodule).
  Nothing in `style.scss` hardcodes a colour — every value is a `var(--token)`. Setting `data-theme` on `<html>` switches between the six themes. The
  selector's first entry, **Auto**, is the default: azure, or midnight when the
  system prefers dark, following the system as it changes (the submodule's
  `theme-onload.js`, inlined in the head, and `theme-switcher.js`, which adds the
  Auto entry itself). Auto stores nothing and choosing it clears a stored theme;
  only a named theme is stored. Without JavaScript the page is azure.
- **Print is black on white whatever the theme**: the `@media print` block at the end
  of `style.scss` points the tokens at the CSS system colours (`Canvas`, `CanvasText`)
  under a light colour scheme, hides everything that is not the text (header, footer,
  switchers, search, related posts) and prints an outside link's address after it.
- `themes.css` is published into `_site/shared-themes/` by the `[[publish]]` entry in `rssite.toml` (rssite
  copies it, with the fonts and the switcher, from the submodule) and linked from `base.html`,
  not `@import`-ed from the SCSS: dart-sass leaves a plain `@import` of a `.css` file as a
  runtime import, and the relative path then resolves against `/style.css` and 404s.
- **Code blocks take their syntax colours from the theme tokens too** (the
  `pre.highlight` rules in `style.scss`, over the scope classes rssite's
  highlighter writes; each colour is a token mixed a third of the way to the text
  colour, for contrast, and the scope spans are first reset to plain text because
  scope names such as `control` and `tag` are also classes of this site). rssite's own `highlight.css` is one fixed light palette,
  unreadable on the dark themes, so it is not written (`highlight_css = false`
  under `[markdown]` in `rssite.toml`).
- Prefer external stylesheets over inline `<style>` blocks or `style=` attributes.

## Git Conventions

- Branch: `master` (main)
- Commits are often auto-generated with no message
- GPG signing enabled
- Pull strategy: rebase

## Important Notes

- `_site/` is generated — never edit it. Edit `content/`, `templates/`, `sass/` or
  `static/` and rebuild.
- The data collection app and its pages are gone (2026-11-23): what they
  showed (the films and series, the publishers, the organizations I taught at,
  taught for, consulted for, studied at or was certified by, and the
  certifications) lives in My World now (myworld.stream). If a page ever
  loads data again, **it reads JSON, not YAML** — js-yaml took ~399ms on the
  6.5MB YouTube dataset the site had then against ~31ms for `JSON.parse`.
- The blog index has a search box (`static/blog-search.js`) over rssite's
  `<lang>/search.json` (`[search]` in `rssite.toml`). It indexes titles, opening
  text, tags and the full text (`content = true`, ~800 KB gzipped per language
  against ~55 KB without it; fetched only on the first non-empty query). The box links as `/en/blog/?q=…`.
  It has three modes: `simple` (substring over titles, opening text and tags),
  `full` (the full text too) and `semantic` (posts ranked by meaning, through
  the word vectors in `static/data/vectors/`, which `scripts/make_word_vectors.py`
  trims from the [veltzer/embeddings](https://github.com/veltzer/embeddings)
  release; a manual step, committed, ~6 MB English, ~11 MB Hebrew and Russian, ~7 MB French, fetched
  only when the semantic mode is used). `search_mode` under `[extra]` in
  `rssite.toml` is the mode a reader starts in, `search_modes` the ones the
  selector beside the box offers (one entry hides it); `?mode=` overrides the
  default for a link.
- Every post page has a read-aloud player (`static/listen.js`, the `#listen`
  block in `templates/page.html`) that speaks the post with the browser's own
  voices (Web Speech API); nothing is generated or hosted. The options
  considered, why this one, how it works and the upgrade path to
  pre-generated audio are in `doc/AUDIO.md`.
- The archive sidebar of `templates/blog.html` reads rssite's `section.page_count`
  and `section.years` (the year archives with their counts). Nothing about it is
  generated or committed.
- **The profile block on the About page is generated — do not hand-edit it.** It
  lives in `data/profiles.yaml` and is rendered by `scripts/gen_profiles.py`
  into `content/about/_index.{en,he,ru,fr}.md`. The YAML holds
  the whole shared block, not just links: `contact` (the email line), `intro`,
  `groups` (the links), and `extras` (the top-committers line, the GitHub stats
  badge, the view counter). Every one carries `_en`, `_he`, `_ru` and `_fr` text so `/he/about/`,
  `/ru/about/` and `/fr/about/` are real translated pages. Only the region between the
  `<!-- BEGIN generated profiles -->` markers is replaced, so the hand-written prose
  above it survives. Edit the YAML, run the script, commit. The build does not
  write the generated content, it checks it: the `profiles` processor runs
  `gen_profiles.py --check`, which fails when a generated file no longer matches
  what the YAML renders to (an edit to the YAML without a rerun, or a hand edit
  inside the block). The fix is to run the script and commit.
- **`data/identity.toml` is generated — do not hand-edit it.** `gen_profiles.py`
  writes it from the same `profiles.yaml`, and `templates/person_jsonld.html`
  (included by `base.html` and by `root.html`, the language chooser at `/`) reads it with
  `load_data()` into the `Person` JSON-LD as schema.org `sameAs`. It is committed
  for the same reason the About page is: the script writes it, and the build only
  checks it is up to date. It lives in `data/`, not `static/`, because it is an
  input of the templates and not a file of the site (in `static/` it was also
  served at `/identity.toml`). Only the identity groups contribute
  (`SAMEAS_GROUPS` in the script): `sameAs` asserts "another page for this same
  person", so the "learning sites I use that have no profiles" group is excluded
  by design — claiming audible.com would be a false identity claim.
- The same `profiles.yaml` also drives `README.md` in the **`../veltzer`** repository
  (the GitHub profile page): its `scripts/update_from_data.py` pulls this repo and
  regenerates the README from `README.md.in` plus the YAML, by hand, since a push
  there is the publish. Neither repo writes into the other; the YAML is the only
  thing that crosses. Both pages render the same block
  in the same order, so the site's About page and the profile README stay identical.
  Only two things are page-local: this site's `title`/lead-in front matter, and the
  README's own `### Mark Veltzer's Github profile` heading plus its `main profile`
  self-link (`MAIN_PROFILE_URL` in that repo's `gen_readme.py`) — the site does not
  link to itself. Anything meant to appear on both belongs in the YAML.
- Custom domain is `veltzer.org` (see `CNAME`); `base_url` in `rssite.toml` matches it,
  and `veltzer.github.io` 301-redirects there. Keep every public URL (canonical tags,
  sitemap, RSS, `og:url`, `robots.txt`) on `veltzer.org` — pointing them at the
  redirecting domain splits SEO ranking off the real site.
- **No legacy-URL redirects, by decision.** The site is built as if it were
  made today: URLs from earlier generators (MkDocs `/YYYY/MM/DD/<slug>/`,
  root-level paths from before English moved to `/en/`, the standalone
  `*.html` apps, the root `/atom.xml`) 404, and nothing maps them. All of it
  was removed on 2026-10-28 (see `doc/DECISIONS.md`). Do not add
  `[[redirects]]`, `pager_aliases`, `feeds.root` or redirect stubs in
  `static/` to rescue an old URL.
- The site holds no API keys. The one it had, the Google Calendar browser key in
  `static/keys.js`, went with the calendar page on 2026-11-25 (see `doc/DECISIONS.md`).
- **Analytics is GoatCounter, switched on**: `extra.analytics` in `rssite.toml`
  names the provider (`"goatcounter"`, `"google"` or `""` for none) and
  `templates/base.html` emits the matching script, guarded on the provider's
  identifier being non-empty. `extra.goatcounter_code` is the GoatCounter site
  code (`veltzer`); the dashboard at `https://veltzer.goatcounter.com` is
  public and every footer links to it. The GA4 measurement ID is still in
  `extra.google_analytics_id` on purpose: GA4 was the provider from
  2026-08-18 to 2026-11-06, nothing was erased, and switching back is the one
  word `analytics = "google"`. That GA4 history is public as a Data Studio
  report (`extra.google_analytics_report`, linked from every footer next to
  the GoatCounter one). Both identifiers are public by design — they
  name the property, they do not grant access to the data. GoatCounter sets no
  cookies, which is why it replaced GA4 (GA4 needed a consent banner the site
  never had); the history is in `doc/ANALYTICS.md` and `doc/DECISIONS.md`.
- Dates are `{{ post.date | date }}` (or `date(long=true)` in a post header): the
  format is each language's `date_format` in `rssite.toml`, and the month names come
  from `i18n/he.toml`, which is how Hebrew dates are produced. `now()` is not available to
  templates: the output of a build is a function of its sources, so the copyright year
  is `git.year`, the commit's date, and it is on the colophon, not in the footer.
- **Only the colophon names the build.** `templates/colophon.html`
  (`/en/colophon/`, `/he/colophon/`, linked from every footer and from the
  root chooser) is the one template that reads `git`, `build` or
  `rssite.version`: the commit, the build time, the generator's version and
  the copyright year. Reading `git` makes the commit's files sources of a
  page, so when every footer named the commit, every commit rebuilt and
  redeployed every page. Now a commit rebuilds the colophon and whatever its
  own changes touch, and every other page is byte-for-byte what the last
  build wrote. Do not put any of them back into `base.html`, `root.html` or
  any other template; `rssite plan` shows it at once (only the two colophon
  outputs may list `.git/...` sources).
- The colophon also shows the build and deploy times in UTC and in the
  reader's own time zone (`static/colophon-times.js`). The build time comes
  from `build.time` in the page; the deploy time is not known at build time,
  so the script reads it from the `Last-Modified` header GitHub Pages serves
  the page with (a HEAD request for the page itself). The table is hidden
  until the script fills it.
- Site uses `.nojekyll` to bypass Jekyll processing on GitHub Pages.
- CI checks out submodules recursively; without that the build fails on missing tokens.

## Migration notes (traps that outlived MkDocs)

- **Do not add `mkdocs-static-i18n` or any MkDocs i18n plugin.** They are incompatible
  with the `blog` plugin, and the failure is silent: the build exits 0 while emitting
  *zero* post pages. This is why the site moved off MkDocs. Full write-up in
  `doc/IMPROVEMENTS.md` under "Internationalization".
- Several 2010–2011 posts were imported from WordPress and the import ate `<` characters,
  truncating code listings. One (the grep post) has been reconstructed; if a code block in
  an old post looks impossible, suspect this rather than the author.
- The build cache can restore stale output. If a rebuild seems to ignore your change, run
  `rsconstruct clean all` before rebuilding.

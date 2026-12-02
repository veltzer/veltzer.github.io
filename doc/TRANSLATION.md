# Translation (Hebrew, Russian and French)

The state of the Hebrew version of the site: what is translated, how, and what
is deliberately left in English. Written 2026-11-08, after the footer, the
chess viewer and the calendar were translated. The status below is final
unless something changes: the remaining gaps are decided, not pending. (The
chess viewer was removed on 2026-11-20.)

## Translated

- **Every page.** Every page under `content/` has a Hebrew file
  (`*.he.md` beside each `*.en.md`), and none of the Hebrew files has English
  body text. That covers the blog posts, training, education,
  about and the section pages.
- **The site's own strings.** Every key in `i18n/en.toml` has a value in
  `i18n/he.toml`; a missing key fails the build. That covers the nav, the
  language and theme pickers, dates, the footer and the blog search.
- **The footer.** The two provenance lines are `footer_*` keys
  (`templates/base.html`). Names, the version and the address sit in `<bdi>`
  so they do not reorder the Hebrew sentence.
- **The calendar** (`content/calendar/_index.en.md`). It uses the `calendar_*`
  keys, handed to FullCalendar as an inline locale object instead of
  vendoring FullCalendar's locale files. Month and day names come from `Intl`
  under the page's language code, and the direction follows the page.

## Not translated, by decision

- **Syllabi, Slides and Animations.** They are not pages of this site any
  more (2026-11-24): the Training menu links to the teaching repositories' own
  sites, `/teaching-syllabi/`, `/teaching-slides/` and `/teaching-animations/`,
  which are English only. Translating them means adding translations in the
  teaching repositories, a large job (syllabi alone is ~390KB). Decided
  2026-11-08: not worth doing.
- **The data itself.** Movie and course titles, reviews and
  company names in the collections are content, not interface. Translating
  them would mean keeping a Hebrew copy of the data.
- **Proper names.** Theme names (Azure, Paper, Midnight, Nord, Solarized, Rosé
  Pine), brand and account names on the About page, technical tag names
  (`php`, `mysql`), and English titles of cited books and papers in posts.
- **The 404 page.** GitHub Pages serves one `/404.html` for every language, so
  it cannot know the reader's language. It shows both languages.

## Checked by the build

- **The Hebrew feeds and the share cards of Hebrew posts.** Read on
  2026-11-19, which found two things: every tag feed under `/he/tags/` was
  titled with the English site title, and every entry of every Hebrew feed
  named the author in English. Both were rssite's (fixed in 0.1.29: a
  section's or a term's feed uses the language's title, and a language can
  set its own `author`, which `rssite.toml` now does). The cards were
  clean: their text is the name from `home_title`, the post's title and its
  tags. `scripts/check_hebrew.py` now checks all of it on every build
  (`doc/SCRIPTS.md`), so neither needs reading by hand again.

## How it fits together

- **A page** has an `.en.md` and an `.he.md` file. Applications whose body
  exists once (the calendar) set `body_from = "en"` in the Hebrew file and
  take their strings from i18n.
- **An app's strings** are keys with a common prefix in both i18n files. The
  template sets `strings_prefix` and includes `page_strings.html`, which
  writes every matching key from `en.toml`, looked up with `trans()`, into
  `window.pageStrings`. `app.html` takes
  it from `[extra] strings_prefix` in the page's front matter. Placeholders
  are `{name}`, filled in by the app's `t(key, values)`.
- **Adding a string**: add the key to both `i18n/en.toml` and `i18n/he.toml`.
  A key missing from `he.toml` fails the build.

## How the audit was done

Checked on 2026-11-08 by:

- **Files and keys.** Checking that every `.en.md` has an `.he.md` and that
  `en.toml` and `he.toml` have the same keys.
- **Hebrew page text.** Measuring the share of Hebrew letters in each `.he.md`
  body (code blocks, tags and URLs left out).
- **Built pages.** Parsing every built page under `_site/he/` for visible
  English text (scripts, styles, code and `lang="en"` blocks left out).
- **Script strings.** Grepping the page scripts and `static/*.js` for
  hard-coded English.
- **In the browser.** Opening the Hebrew chess, calendar and footer, plus the
  English chess page, to confirm nothing changed in English.

Repeat these checks after adding an app or a page template.

## Russian (started 2026-11-21)

Russian is the third language of the site. The posts were translated in
batches, newest first, all on 2026-11-21; since the last batch every post has
its `.ru.md` and `require_translations` demands it of every new post, as it
does the Hebrew. Around the posts:
`i18n/ru.toml` (every key, with genitive month names for dates), the section
pages (the apps and the calendar take their body from English, like Hebrew),
the About page (the `_ru` fields of `profiles.yaml`), the share cards
(Liberation Sans, since Outfit has no Cyrillic), the root chooser and the
semantic search's vectors (`make_word_vectors.py --languages ru`, to rerun
after adding Russian posts).

While the translation was partial, the blog had no `require_translations`,
`check_post_names.py` paired English and Hebrew instead, and a Russian post
linked to an untranslated one as `@/blog/<stem>.en.md`. All three went with
the last batch.

Not yet done: no aspell spellcheck for Russian (it needs `aspell-ru`) and no
`check_hebrew.py` counterpart for leftover English in Russian posts.

### Tag glossary

Tags pair by position across all three languages, so an English tag must
always become the same Russian tag. A new English tag gets its entry here
(the rest of what concerns tags is in `doc/TAGS.md`):

| en | ru | en | ru |
| --- | --- | --- | --- |
| politics | политика | religion | религия |
| philosophy | философия | epistemology | эпистемология |
| direct-democracy | прямая-демократия | opinion | мнение |
| history | история | science | наука |
| culture | культура | psychology | психология |
| ethics | этика | economics | экономика |
| statistics | статистика | atheism | атеизм |
| programming | программирование | bible | библия |
| game-theory | теория-игр | finance | финансы |
| education | образование | technology | технологии |
| neuroscience | нейронауки | security | безопасность |
| israel | израиль | command-line | командная-строка |
| law | право | media | медиа |
| sysadmin | системное-администрирование | probability | вероятность |
| open-source | открытый-код | music | музыка |
| self-hosting | самохостинг | hardware | аппаратное-обеспечение |
| markets | рынки | reference | справочник |
| literature | литература | video | видео |
| audio | аудио | climate | климат |
| blogging | блогинг | browser | браузер |
| archaeology | археология | database | базы-данных |
| theory | теория | embedded | встраиваемые-системы |
| performance | производительность | filesystem | файловые-системы |
| memory | память | fiction | художественная-литература |
| documentation | документация | keyboard | клавиатура |
| debugging | отладка | hebrew | иврит |

Product names stay as they are: linux, windows, ubuntu, debian, wordpress,
php, perl, mysql, java, git, ux.

## The editing pass of 2026-12-01

Every Hebrew and Russian post was reread against its English original and
edited in place: mistranslations corrected (about 700 in Hebrew and 470 in
Russian, as the editors counted them), word-for-word renderings of English
idiom and syntax recast, terms and names brought to their accepted forms, and
quotations from Hebrew sources given in the original wording with Hebrew
citations (`בראשית א, כז`). Dates, slugs, tags, headings, links and code
blocks were left as they were, and a comparison with the previous commit
confirmed it. Where the English itself is wrong or unclear, the translation
follows the evident meaning; the English posts were not touched.

## French (2026-12-01)

French is the fourth language of the site, added and translated in full on
2026-12-01: every post has its `.fr.md`, translated from the English
original by parallel agents, ten posts each, and `require_translations`
demands it of every new post. Around the posts, as for Russian:
`i18n/fr.toml` (every key, with the lower-case French month names), the
section pages, the About page (the `_fr` fields of `profiles.yaml`) and the
site-wide share card `card-fr.jpg`, set in Outfit like the English one,
since Outfit has the French letters.

The semantic search has French since 2026-12-02. The embeddings release
(`veltzer/embeddings`, tag `20261001`) had no French at first, so for a day
`templates/blog.html` offered the French blog only the full-text and title
modes (it still drops the semantic mode for any language missing from
`static/data/vectors/manifest.json`). French was then trained on the frwiki
dump of the same date and added to that release (aligned onto English at
precision@1 0.72, better than Hebrew's 0.56 and Russian's 0.58), and
`make_word_vectors.py --languages fr` wrote the site's slice: 24,000 words,
7.6 MB. Not done, as for Russian: no aspell spellcheck for French and
no check for leftover English in French posts.

### French tag glossary

As with Russian, tags pair by position across all four languages, so an
English tag always becomes the same French tag:

| en               | fr                     | en           | fr                   |
| ---------------- | ---------------------- | ------------ | -------------------- |
| politics         | politique              | religion     | religion             |
| philosophy       | philosophie            | epistemology | épistémologie        |
| direct-democracy | démocratie-directe     | opinion      | opinion              |
| history          | histoire               | science      | science              |
| culture          | culture                | psychology   | psychologie          |
| ethics           | éthique                | economics    | économie             |
| statistics       | statistiques           | atheism      | athéisme             |
| programming      | programmation          | bible        | bible                |
| game-theory      | théorie-des-jeux       | finance      | finance              |
| education        | éducation              | technology   | technologie          |
| neuroscience     | neurosciences          | security     | sécurité             |
| israel           | israël                 | command-line | ligne-de-commande    |
| law              | droit                  | media        | médias               |
| sysadmin         | administration-système | probability  | probabilités         |
| open-source      | logiciel-libre         | music        | musique              |
| self-hosting     | auto-hébergement       | hardware     | matériel             |
| markets          | marchés                | reference    | référence            |
| literature       | littérature            | video        | vidéo                |
| audio            | audio                  | climate      | climat               |
| blogging         | blogue                 | browser      | navigateur           |
| archaeology      | archéologie            | database     | bases-de-données     |
| theory           | théorie                | embedded     | systèmes-embarqués   |
| performance      | performance            | filesystem   | systèmes-de-fichiers |
| memory           | mémoire                | fiction      | fiction              |
| documentation    | documentation          | keyboard     | clavier              |
| debugging        | débogage               | hebrew       | hébreu               |

Product names stay as they are, as in Russian.

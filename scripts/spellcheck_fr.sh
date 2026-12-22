#!/bin/bash
# Spellcheck French posts against the compiled allowlist.
#
# Mirrors scripts/spellcheck_he.sh; see that script and scripts/build_fr_dict.sh
# for why the allowlist is a compiled extra-dictionary and why the paths are
# resolved here rather than in rsconstruct.toml.

set -euo pipefail

root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
dict_dir="${root}/out/aspell"

# The dictionary is an input of this check (dep_inputs in rsconstruct.toml),
# so rsconstruct has built it, from the current word list, before this runs.

check() {
	aspell --lang=fr --encoding=utf-8 \
		--dict-dir="${dict_dir}" \
		--add-extra-dicts=.aspell.fr.rws \
		"$@" list
}

status=0
for file in "$@"; do
	# The front matter's `slug = "..."` line is skipped: a slug is an
	# identifier, not prose. Titles and descriptions are still checked.
	#
	# The sed removes an elided article or pronoun ("l'", "d'", "qu'", ...)
	# from the word it is attached to. aspell's French keeps the apostrophe
	# inside the word, so without this every name needs an entry per
	# elision ("Israël", "d'Israël", "l'Israël"). LC_ALL=C.UTF-8 so that \b
	# and the case folding see letters, not bytes.
	#
	# --mode=markdown: code blocks, inline code and link targets are not
	# prose and are not checked.
	#
	# The second pass: a hyphenated compound is one word to aspell
	# ("donnant-donnant", "Retirez-les"), so a reported word is split at its
	# hyphens and only the parts that are themselves unknown remain.
	#
	# The last grep drops the words with a letter outside Latin-1, aspell's
	# French charset: it cannot judge them and its dictionary cannot hold
	# them (see scripts/spellcheck_en.sh). `|| true`: under pipefail, a grep
	# that filters out every line exits 1 and would fail the whole check
	# with no output.
	misspelled=$(grep -v '^slug = ' "${file}" |
		LC_ALL=C.UTF-8 sed -E "s/\b(l|d|j|m|t|s|n|c|qu|jusqu|lorsqu|puisqu|quoiqu)'/ /gI" |
		check --mode=markdown |
		tr -- '-' '\n' |
		check |
		{ LC_ALL=C.UTF-8 grep -Pv '[^\x00-\xFF]' || true; } |
		LC_ALL=C sort -u)
	if [[ -n "${misspelled}" ]]; then
		echo "Misspelled words in ${file}:"
		echo "${misspelled}"
		status=1
	fi
done

exit "${status}"

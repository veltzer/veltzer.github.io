#!/bin/bash
# Spellcheck Russian posts against the compiled allowlist.
#
# Mirrors scripts/spellcheck_he.sh; see that script and scripts/build_ru_dict.sh
# for why the allowlist is a compiled extra-dictionary and why the paths are
# resolved here rather than in rsconstruct.toml.

set -euo pipefail

root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
dict_dir="${root}/out/aspell"

# The dictionary is an input of this check (dep_inputs in rsconstruct.toml),
# so rsconstruct has built it, from the current word list, before this runs.

check() {
	aspell --lang=ru --encoding=utf-8 \
		--dict-dir="${dict_dir}" \
		--add-extra-dicts=.aspell.ru.rws \
		"$@" list
}

status=0
for file in "$@"; do
	# The front matter's `slug = "..."` line is skipped: a slug is an
	# identifier, not prose. Titles and descriptions are still checked.
	#
	# --mode=markdown: code blocks, inline code and link targets are not
	# prose and are not checked.
	#
	# The second pass: aspell's Russian keeps a hyphenated compound as one
	# word and knows few of them ("что-то", "по-моему", "ввода-вывода" are
	# all reported), so a reported word is split at its hyphens and only the
	# parts that are themselves unknown remain.
	#
	# The grep keeps the words written in Cyrillic alone. aspell's Russian
	# charset is KOI8-R: a Latin word ("Linux", an English title) or a word
	# with a stress mark is one it cannot judge and its dictionary cannot
	# hold. LC_ALL=C.UTF-8 on that grep: under a plain C locale -P matches
	# bytes, not code points. `|| true`: under pipefail, a grep that filters
	# out every line exits 1 and would fail the whole check with no output.
	misspelled=$(grep -v '^slug = ' "${file}" |
		check --mode=markdown |
		tr -- '-' '\n' |
		check |
		{ LC_ALL=C.UTF-8 grep -P '^\p{Cyrillic}+$' || true; } |
		LC_ALL=C sort -u)
	if [[ -n "${misspelled}" ]]; then
		echo "Misspelled words in ${file}:"
		echo "${misspelled}"
		status=1
	fi
done

exit "${status}"

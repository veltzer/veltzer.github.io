#!/bin/bash
# Compile the Russian spellcheck allowlist into an aspell dictionary.
#
# Mirrors scripts/build_he_dict.sh, and for the same reasons: `aspell create
# master` resolves a relative output path against /usr/lib/aspell rather than
# the working directory, and the allowlist reaches aspell as a compiled extra
# dictionary rather than a --personal wordlist, which aspell does not read as
# UTF-8 (see scripts/build_en_dict.sh).
#
# aspell's Russian charset is KOI8-R, so every word in the list is Cyrillic
# only: a word with any other letter cannot be added, and
# scripts/spellcheck_ru.sh never reports one.

set -euo pipefail

root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
src="${root}/.aspell.ru.txt"
out_dir="${root}/out/aspell"
# rsconstruct derives the expected output name from the source filename.
out="${out_dir}/.aspell.ru.rws"

mkdir -p "${out_dir}"

# The language data file ships in aspell-ru, not with aspell itself; without it
# `create master` fails with a bare non-zero exit. See scripts/build_en_dict.sh.
if [[ ! -f /usr/lib/aspell/ru.dat ]]; then
	echo "error: /usr/lib/aspell/ru.dat is missing -- install the aspell-ru package" >&2
	exit 1
fi

# LC_ALL=C: a UTF-8 locale makes sort -u collate distinct strings as equal and
# silently drop entries.
# Build to a temp file and rename into place, so the dictionary is never a
# half-written file -- see scripts/build_en_dict.sh.
tmp="${out}.$$"
trap 'rm -f "${tmp}"' EXIT
LC_ALL=C sort -u "${src}" |
	aspell --lang=ru --encoding=utf-8 create master "${tmp}"
mv -f "${tmp}" "${out}"

word_count="$(LC_ALL=C sort -u "${src}" | wc -l)"
echo "built ${out} (${word_count} words)"

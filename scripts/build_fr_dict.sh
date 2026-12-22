#!/bin/bash
# Compile the French spellcheck allowlist into an aspell dictionary.
#
# Mirrors scripts/build_he_dict.sh, and for the same reasons: `aspell create
# master` resolves a relative output path against /usr/lib/aspell rather than
# the working directory, and the allowlist reaches aspell as a compiled extra
# dictionary rather than a --personal wordlist, which aspell does not read as
# UTF-8 (see scripts/build_en_dict.sh).
#
# aspell's French charset is Latin-1, so no word in the list has a letter
# outside it: such a word cannot be added, and scripts/spellcheck_fr.sh
# never reports one.

set -euo pipefail

root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
src="${root}/.aspell.fr.txt"
out_dir="${root}/out/aspell"
# rsconstruct derives the expected output name from the source filename.
out="${out_dir}/.aspell.fr.rws"

mkdir -p "${out_dir}"

# The language data file ships in aspell-fr, not with aspell itself; without it
# `create master` fails with a bare non-zero exit. See scripts/build_en_dict.sh.
if [[ ! -f /usr/lib/aspell/fr.dat ]]; then
	echo "error: /usr/lib/aspell/fr.dat is missing -- install the aspell-fr package" >&2
	exit 1
fi

# LC_ALL=C: a UTF-8 locale makes sort -u collate distinct strings as equal and
# silently drop entries.
# Build to a temp file and rename into place, so the dictionary is never a
# half-written file -- see scripts/build_en_dict.sh.
tmp="${out}.$$"
trap 'rm -f "${tmp}"' EXIT
LC_ALL=C sort -u "${src}" |
	aspell --lang=fr --encoding=utf-8 create master "${tmp}"
mv -f "${tmp}" "${out}"

word_count="$(LC_ALL=C sort -u "${src}" | wc -l)"
echo "built ${out} (${word_count} words)"

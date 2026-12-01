+++
date = 2014-08-03
description = "La syntaxe LilyPond que je cherche sans cesse, sur une seule page courte : squelette, hauteurs, mode relatif, durées, accords, nuances, paroles, voix, portées, reprises et compilation."
slug = "lilypond-cheat-sheet"
title = "Aide-mémoire LilyPond : tout ce que je cherche, sur une seule page"

[taxonomies]
tags = ["musique", "référence"]
+++

LilyPond est à la partition ce que LaTeX est au document : on décrit la musique dans un fichier texte et un compilateur produit une belle gravure. Le prix à payer est le même qu'avec LaTeX. La syntaxe est compacte, il y en a beaucoup, et j'oublie les parties que j'utilise rarement. Voici la page que j'aurais aimé avoir, volontairement courte : les constructions qui couvrent presque toutes les pièces que je mets en page, et rien d'autre.

**Tout ce qui suit va dans un fichier texte brut terminé par `.ly`, et `lilypond file.ly` le transforme en `file.pdf`.**

## Le squelette

```lilypond
\version "2.18.2"

\header {
  title = "Example"
  composer = "Anonymous"
}

\relative c' {
  \clef treble
  \key g \major
  \time 3/4
  d4 g b | a2. | \bar "|."
}
```

La ligne `\version` est obligatoire et permet à l'outil `convert-ly` de mettre votre fichier à jour quand la syntaxe change. Les accolades après `\relative` contiennent la musique.

## Hauteurs et altérations

Les notes sont les lettres minuscules `c d e f g a b`. Les dièses et les bémols sont des suffixes : `cis` est do dièse, `bes` est si bémol, `cisis` et `beses` sont le double dièse et le double bémol. `r` est un silence, `s` est un espaceur muet qui occupe du temps sans rien imprimer.

Les octaves se marquent avec `'` (vers le haut) et `,` (vers le bas). En mode absolu, `c'` est le do central, `c''` l'octave au-dessus, `c` l'octave en dessous.

## Le mode relatif

Presque tout le monde écrit en mode relatif, parce qu'il supprime la plupart des marques d'octave. Dans `\relative c' { ... }`, chaque note est placée dans l'octave qui la rapproche le plus de la note précédente, à une quarte près. Quand l'intervalle est d'une quinte ou plus, on ajoute `'` ou `,` pour dire dans quel sens sauter :

```lilypond
\relative c' { c d e f g a b c }      % one rising scale, no marks needed
\relative c' { c g' c, }              % g a fifth up, then c a fourth down
```

L'argument de `\relative` ne fixe la référence que pour la première note.

## Durées

Un nombre après la note donne la durée : `c1` ronde, `c2` blanche, `c4` noire, `c8` croche, `c16` double croche. Un point rallonge de moitié : `c4.`. Une durée reste en vigueur jusqu'à ce qu'on en écrive une nouvelle, donc `c4 d e f` fait quatre noires.

Les liaisons de prolongation s'écrivent avec `~`, les tuplets avec `\tuplet` :

```lilypond
c4~ c8 d8 | \tuplet 3/2 { e8 f g } a4
```

Les contrôles de mesure avec `|` sont facultatifs mais attrapent les erreurs de décompte : LilyPond avertit quand une barre de mesure tombe au mauvais endroit.

## Armure, chiffrage, clé

```lilypond
\key d \minor
\time 6/8
\clef bass
```

Clés : `treble`, `bass`, `alto`, `tenor`, `percussion`. Une armure s'écrit `\key` suivi d'une hauteur et de `\major` ou `\minor`. Changer l'un d'eux en cours de pièce revient simplement à l'écrire de nouveau à l'endroit du changement.

## Accords

Les notes simultanées vont entre chevrons, avec la durée après le chevron fermant :

```lilypond
<c e g>4 <d f a>4 <e g c'>2
```

Pour les chiffrages d'accords au-dessus de la portée, on utilise le mode accords, où une lettre et un suffixe nomment l'accord :

```lilypond
\chords { c1 f2 g2:7 a1:m }
```

## Nuances, articulation, tempo

Les nuances s'attachent à une note par une barre oblique inverse : `c4\p d\mf e\f f\ff`. Crescendo et decrescendo sont `\<` et `\>`, terminés par `\!` :

```lilypond
c4\< d e f\! g4\> f e d\!
```

Les signes d'articulation sont des suffixes : `c4-.` staccato, `c4->` accent, `c4-^` marcato, `c4\fermata`. Les liaisons de phrasé sont des parenthèses autour de la phrase : `c4( d e f)`. Les liaisons de phrasé secondaires utilisent `\(` et `\)`.

Le tempo se place au début de la musique :

```lilypond
\tempo "Allegro" 4 = 120
```

## Paroles

On écrit la mélodie, puis on y attache les mots, une syllabe par note ; les tirets relient les syllabes d'un mot et `__` prolonge une syllabe sur plusieurs notes :

```lilypond
\relative c' {
  \time 4/4
  c4 d e f | g2 g
}
\addlyrics {
  Twin -- kle twin -- kle lit -- tle star
}
```

`\addlyrics` suit l'expression musicale à laquelle il se rapporte. Pour plusieurs couplets, on le répète.

## Plusieurs voix et plusieurs portées

Deux voix indépendantes sur une même portée :

```lilypond
\relative c'' {
  << { e4 f g a } \\ { c4 d e f } >>
}
```

Les `<<` et `>>` signifient « simultané », et `\\` sépare le contenu en voix dont les hampes pointent en sens opposés.

Plusieurs portées s'écrivent avec un `\new StaffGroup` ou, pour le piano, un `\new PianoStaff`, contenant chacun des blocs `\new Staff` :

```lilypond
\new PianoStaff <<
  \new Staff = "right" \relative c'' { c4 d e f | g1 }
  \new Staff = "left"  \relative c  { \clef bass c4 e g e | c1 }
>>
```

## Reprises

```lilypond
\repeat volta 2 { c4 d e f }
\alternative { { g2 g } { g2 c } }
```

`volta` imprime les barres de reprise et les fins alternatives ; `\repeat unfold 2 { ... }` écrit au contraire la musique deux fois.

## Compilation

```bash
lilypond piece.ly           # produces piece.pdf and piece.midi if \midi is present
lilypond --png piece.ly     # a PNG instead
convert-ly -e piece.ly      # update the file to the installed version's syntax
```

Ajoutez un bloc `\layout { }` pour la gravure et un bloc `\midi { }` pour le son, dans un `\score { ... }`, quand vous voulez les deux à partir d'un seul fichier.

## Pourquoi une aide-mémoire aussi courte

Parce que le manuel est excellent et énorme, et que je ne veux pas du manuel. Je veux la vingtaine de choses qui couvrent un hymne, un air populaire, un exercice à deux voix et une grille d'accords. C'est ce qu'on trouve ci-dessus. **Quand une pièce demande quelque chose qui n'est pas sur cette page, c'est le signal pour ouvrir le manuel, et pas avant.**

+++
description = "Comment ce site est fait : le générateur, la construction, les vérifications et l'hébergement, et de quel commit sont issues les pages que vous lisez."
template = "colophon.html"
title = "Colophon"
+++

Ce site est statique. Chaque page est un fichier, écrit à l'avance et servi
tel quel par GitHub Pages sous `veltzer.org` ; rien ne s'exécute sur un
serveur pendant que vous lisez.

- **Générateur.** [rssite](https://github.com/veltzer/rssite), un générateur
  de sites statiques que j'ai écrit en Rust, transforme les billets en
  Markdown et les gabarits Tera en pages dans les quatre langues, ainsi que
  les flux, le plan du site et l'index de recherche.
- **Construction.** [rsconstruct](https://github.com/veltzer/rsconstruct), mon
  outil de construction, lance rssite avec les vérifications : le HTML est
  validé, le JavaScript, le CSS, le Python et le shell passent par des
  linters, et l'orthographe du blog est vérifiée en anglais et en hébreu. Il
  ne reconstruit que ce qui a changé, et GitHub Actions le lance à chaque
  push.
- **Design.** Les couleurs, les polices et les thèmes viennent d'un ensemble
  de jetons de design partagé avec mes sites de formation.
- **Mesure d'audience.** [GoatCounter](https://veltzer.goatcounter.com), qui
  ne dépose aucun cookie ; son tableau de bord est public.
- **Sources.** Tout, y compris cette page, se trouve dans
  [veltzer/veltzer.github.io](https://github.com/veltzer/veltzer.github.io).

Les détails de la construction ci-dessous changent à chaque commit. Ils sont
sur cette page plutôt qu'en pied de chaque page, pour qu'un commit qui modifie
un billet ne reconstruise et ne redéploie que ce billet, et que toutes les
autres pages restent exactement ce qu'elles étaient.

+++
date = 2013-03-17
description = "Les sous-titres souples s'ajoutent comme une piste avec mkvmerge ou ffmpeg, en quelques secondes et sans perte de qualité ; ne les incrustez que si un appareil vous y force. Plus un script pour apparier des fichiers en masse."
slug = "muxing-subtitles-into-video"
title = "Intégrer des sous-titres à un fichier vidéo sous Linux"

[taxonomies]
tags = ["linux", "vidéo", "ligne-de-commande"]
+++

Vous avez téléchargé un film et un fichier de sous-titres `.srt` correspondant, et vous voudriez que les deux voyagent ensemble, pour que n'importe quel lecteur affiche les sous-titres sans qu'on lui dise où les trouver. Il y a deux façons de s'y prendre, et la différence compte.

## Sous-titres souples : les garder comme une piste

Un sous-titre souple est une piste distincte à l'intérieur du conteneur, à côté de la vidéo et de l'audio. Le lecteur peut l'activer ou la désactiver, et la vidéo n'est pas touchée : pas de perte de qualité, et l'opération prend une seconde puisque rien n'est ré-encodé.

Avec `mkvmerge`, du paquet mkvtoolnix, vers un fichier Matroska :

```bash
mkvmerge -o movie.mkv movie.mp4 --language 0:eng subtitles.srt
```

Avec `ffmpeg`, en copiant tous les flux et en ajoutant la piste de sous-titres :

```bash
ffmpeg -i movie.mp4 -i subtitles.srt -c copy -c:s mov_text movie_out.mp4
```

Le `-c copy` est l'essentiel : il demande de copier les flux tels quels plutôt que de les ré-encoder. Pour une sortie MKV, on peut supprimer `mov_text` et laisser le SRT rester un SRT ; `mov_text` est le codec de sous-titres que veut le MP4.

Le souple est le bon choix par défaut. Il est sans perte, réversible, et laisse le spectateur choisir.

## Sous-titres durs : les incruster

Parfois il faut que les sous-titres soient peints dans l'image elle-même, parce que l'appareil visé ne sait pas afficher une piste de sous-titres, ou parce que vous téléversez ailleurs, vers un service qui les ignore. C'est ce qu'on appelle l'incrustation, et elle ré-encode la vidéo : c'est donc plus lent et cela coûte un peu de qualité :

```bash
ffmpeg -i movie.mp4 -vf subtitles=subtitles.srt movie_hardsubbed.mp4
```

Une fois incrustés, on ne peut plus les désactiver. Ne le faites que si vous y êtes obligé.

## Apparier des fichiers en masse

Si vous avez un dossier de vidéos et un dossier de sous-titres nommés de la même façon, extension mise à part, vous ne voulez pas taper la commande une fois par fichier. Voici un petit script Python qui les apparie par nom de base et intègre chacun :

```python
#!/usr/bin/env python
import subprocess
from pathlib import Path

for video in Path(".").glob("*.mp4"):
    srt = video.with_suffix(".srt")
    if not srt.exists():
        print(f"no subtitle for {video.name}, skipping")
        continue
    out = video.with_name(video.stem + ".subbed.mkv")
    subprocess.run(
        ["mkvmerge", "-o", str(out), str(video),
         "--language", "0:eng", str(srt)],
        check=True,
    )
    print(f"{video.name} + {srt.name} -> {out.name}")
```

Il sélectionne chaque `.mp4` par motif, cherche le `.srt` de même nom, saute ceux qui n'ont pas de correspondance au lieu d'échouer, et écrit un nouveau `.subbed.mkv` pour laisser les originaux intacts. Adaptez le motif et l'étiquette de langue à votre cas.

## Lequel choisir

Prenez les sous-titres souples sauf si quelque chose vous force la main. Ils ne coûtent rien, ils sont réversibles, et ils laissent le choix à celui qui regarde. N'incrustez que pour un appareil ou un service incapable de lire une piste de sous-titres, et gardez la copie à sous-titres souples comme master.

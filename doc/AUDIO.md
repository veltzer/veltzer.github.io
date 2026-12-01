# Audio: listening to the blog

Readers can listen to a post instead of reading it. This file records the
ways that could be done, which one the site uses, why, and what would make
it worth adding another.

## The numbers that shape the choice

Measured on 2026-12-01:

| | English | Hebrew | Russian |
| --- | --- | --- | --- |
| Posts | 456 | 456 | 456 |
| Markdown source | 2.5 MB | 3.4 MB | 4.6 MB |

That is about 7 million characters of text in all (Hebrew and Russian take
two bytes a letter). An average English post is about 900 words, roughly
six minutes of speech.

Audio files for every post in three languages, compressed for speech
(Opus, mono, 24-48 kbit/s), come to roughly 1.5-3 GB. GitHub Pages caps a
site at 1 GB, so pre-generated audio cannot live in this repository or be
served from Pages.

## The options

### 1. The browser reads the post (Web Speech API) - chosen

A script on the post page hands the post's text to the browser's own
speech engine (`window.speechSynthesis`). The voice is whatever the
reader's system has.

- Costs nothing, stores nothing, needs no build step and no service.
- Every post, including a new one, has audio the moment it is published,
  and an edited post is never out of step with its audio.
- No third party and no tracking, in line with the site's other choices
  (GoatCounter instead of GA4, no cookies).
- Highlighting the part being read, following it down the page, speed and
  voice choice are all easy, because the text being read is the page
  itself.
- The quality depends on the reader's device: good on macOS, iOS, Android
  and Edge on Windows, robotic on Linux (speech-dispatcher with espeak), and
  absent in Chrome on Linux without speech-dispatcher.
- Hebrew is the weak spot: many desktop systems have no Hebrew voice.
- Browser quirks have to be worked around: Chrome drops an utterance after
  about fifteen seconds, and `pause()` is unreliable on Android.

### 2. Pre-generated audio files from a neural voice

A script, run by hand like `scripts/make_word_vectors.py`, turns every post
into an audio file, and the post page carries an `<audio>` player.

| Engine | Hebrew | Russian | Rough cost for all posts |
| --- | --- | --- | --- |
| Google Cloud Text-to-Speech (WaveNet / Neural2) | good | good | $100-150 once |
| OpenAI TTS | fair | good | about the same |
| ElevenLabs | good | good | roughly ten times more |
| Piper, Meta MMS (local, open source) | weak or none | good | free |

- The same voice for every reader, and far better than most built-in
  voices, Hebrew included.
- The files could also feed a podcast feed, so the blog could be
  subscribed to in a podcast app.
- Hosting is the catch: 1.5-3 GB must live outside Pages, in a GCS bucket,
  Cloudflare R2 (no egress charges) or GitHub Release assets. That is an
  outside dependency and, for a bucket, a bill and credentials.
- It is a step that goes stale: an edited post keeps its old audio until
  someone regenerates it. A build check (like `gen_profiles.py --check`)
  would have to flag a post whose text changed after its audio was made,
  which means the build needs to know what the audio was made from.
- A cost per new post and per edit, small but not zero.

### 3. A hosted text-to-speech widget

Services such as BeyondWords, ElevenLabs Audio Native or Trinity Audio: one
script tag, and the service generates, hosts and plays the audio.

- The least work.
- A third-party script on every post page, usually with tracking and often
  cookies: exactly what the site moved away from when GA4 was replaced by
  GoatCounter.
- Usually a monthly charge by word count, and Hebrew support is poor or
  missing in most of them.
- Ruled out.

### 4. Recording the posts by hand

- The most authentic: the author's own voice.
- Hours per post, times 456 posts, times three languages. It also needs
  option 2's hosting.
- Sensible only for a handful of chosen posts, if ever.

## Why option 1, for now

It is the only option with no cost, no hosting, no outside service and
nothing that can go stale, and it covers every post in every language on
the day it is published. Its weakness, voice quality that depends on the
device, falls on readers who have a poor voice or none; for them the player
does not appear at all, so the page is no worse than before.

Option 2 is not rejected, only deferred: the player was built so that it can
grow into it (see *Upgrade path*).

## How the player works

`static/listen.js`, and the `#listen` block in `templates/page.html` with
its strings (`listen_*`) in `i18n/{en,he,ru}.toml`:

- The player is `hidden` in the HTML. The script shows it only when the
  browser has `speechSynthesis` and at least one voice for the page's
  language. Voices arrive asynchronously in Chrome (`voiceschanged`), so
  the player may appear a moment after the page. Android reports Hebrew
  voices as `iw-IL`, which counts as Hebrew.
- The text is the post title and the blocks of the post body (paragraphs,
  headings, list items, table cells, captions), each block's own text
  without the blocks nested in it. Code blocks and the heading anchors are
  skipped.
- Each block is split into sentences with `Intl.Segmenter`, and a sentence
  longer than 220 characters is cut at a comma or a space, so no single
  utterance runs long enough for Chrome to drop it.
- Pause cancels the speech; Resume starts the interrupted sentence again.
  A change of speed or voice restarts the current sentence the same way.
- The block being read gets `.listen-current` and is scrolled into view
  when it is off the screen (smoothly unless the reader prefers reduced
  motion). The counter shows the block number out of the total.
- The chosen speed and voice are stored per language in `localStorage`
  (`veltzer-listen-<lang>`). Leaving the page stops the speech. The player
  is hidden when printing.

## Upgrade path

If built-in voices turn out to be too poor, Hebrew first:

1. Generate audio for one language with Google Cloud TTS (the gcloud login
   already exists) and host it outside Pages.
2. Have the player play the file when the post has one, and fall back to
   the browser's voice when it does not. The page markup does not need to
   change.
3. Add the staleness check before trusting the files, and consider a
   podcast feed once the files exist.

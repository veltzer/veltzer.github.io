// Read a blog post aloud, on the post page, with the browser's own voices
// (the Web Speech API's speechSynthesis). Nothing is generated or stored on
// the site: the text is the post as it is on the page, and the voice is
// whatever the reader's system has for the page's language.
//
// The player in templates/page.html is hidden, and stays hidden unless this
// browser can speak and has at least one voice for the page's language. That
// matters most for Hebrew, which many desktop systems have no voice for; a
// button that then speaks Hebrew with an English voice is worse than none.
// Voices arrive asynchronously in Chrome (voiceschanged), so the player can
// appear a moment after the page.
//
// The text is read one sentence at a time (Intl.Segmenter), because Chrome
// stops a long utterance after about fifteen seconds. Pausing cancels the
// speech and resuming starts the current sentence again: speechSynthesis's
// own pause() is unreliable (Android's Chrome treats it as cancel), and a
// sentence repeated is better than one lost. A change of speed or voice
// restarts the current sentence the same way.
//
// The block being read (a paragraph, heading or list item) is marked with
// .listen-current and scrolled into view when it is off the screen. Code
// blocks are skipped: read aloud they are noise.
(function () {
    'use strict';

    const player = document.getElementById('listen');
    const body = document.querySelector('.post-body');
    const synth = window.speechSynthesis;
    if (!player || !body || !synth || typeof SpeechSynthesisUtterance === 'undefined') return;

    const lang = document.documentElement.lang;
    const locales = { en: 'en-US', he: 'he-IL', ru: 'ru-RU', fr: 'fr-FR' };
    const playButton = document.getElementById('listen-play');
    const stopButton = document.getElementById('listen-stop');
    const rateSelect = document.getElementById('listen-rate');
    const voiceSelect = document.getElementById('listen-voice');
    const progress = document.getElementById('listen-progress');
    const label = {
        play: player.dataset.play,
        pause: player.dataset.pause,
        resume: player.dataset.resume,
    };
    const storeKey = 'veltzer-listen-' + lang;
    const BLOCKS = 'h1, h2, h3, h4, h5, h6, p, li, dt, dd, th, td, figcaption';
    const MAX_CHUNK = 220;

    let voices = [];
    let items = null; // [{ el, text }], one per sentence, built on first play
    let blockCount = 0;
    let index = 0;
    let state = 'stopped'; // 'stopped' | 'playing' | 'paused'
    // Bumped on every cancel, so the end event of a cancelled utterance,
    // which some browsers still fire, cannot advance the reading.
    let generation = 0;

    // "he_IL", "iw-IL" (Android's old code for Hebrew) and "he-il" are all he.
    function voiceLanguage(voice) {
        const code = voice.lang.replace('_', '-').toLowerCase().split('-')[0];
        return code === 'iw' ? 'he' : code;
    }

    function loadVoices() {
        voices = synth.getVoices().filter(function (v) { return voiceLanguage(v) === lang; });
        if (voices.length === 0) {
            player.hidden = true;
            return;
        }
        let stored = null;
        try { stored = JSON.parse(localStorage.getItem(storeKey) || 'null'); } catch { /* storage blocked */ }
        const wanted = stored && stored.voice;
        const preferred = voices.find(function (v) { return v.name === wanted; }) ||
            voices.find(function (v) { return v.default; }) || voices[0];
        voiceSelect.replaceChildren();
        voices.forEach(function (v) {
            const option = document.createElement('option');
            option.value = v.name;
            option.textContent = v.name;
            option.selected = v === preferred;
            voiceSelect.appendChild(option);
        });
        voiceSelect.hidden = voices.length < 2;
        if (stored && stored.rate) rateSelect.value = String(stored.rate);
        player.hidden = false;
    }

    function save() {
        try {
            localStorage.setItem(storeKey, JSON.stringify({ voice: voiceSelect.value, rate: Number(rateSelect.value) }));
        } catch { /* storage blocked */ }
    }

    // A block's own text: without the blocks nested in it (a list inside a
    // list item is read as its own items), code blocks and heading anchors.
    function ownText(el) {
        const copy = el.cloneNode(true);
        copy.querySelectorAll(BLOCKS + ', pre, .heading-anchor').forEach(function (n) { n.remove(); });
        return copy.textContent.replace(/\s+/g, ' ').trim();
    }

    // Sentences, and a sentence longer than MAX_CHUNK cut at the last comma
    // or space before it, so no single utterance runs long enough for
    // Chrome to drop it.
    function chunks(text) {
        let sentences;
        if (typeof Intl.Segmenter === 'function') {
            const seg = new Intl.Segmenter(lang, { granularity: 'sentence' });
            sentences = Array.from(seg.segment(text), function (s) { return s.segment.trim(); });
        } else {
            sentences = text.match(/[^.!?]+[.!?]*/g) || [text];
        }
        const out = [];
        sentences.forEach(function (s) {
            let rest = s.trim();
            while (rest.length > MAX_CHUNK) {
                const head = rest.slice(0, MAX_CHUNK);
                let cut = Math.max(head.lastIndexOf(', '), head.lastIndexOf('; '));
                if (cut < MAX_CHUNK / 2) cut = head.lastIndexOf(' ');
                if (cut <= 0) cut = MAX_CHUNK;
                out.push(rest.slice(0, cut + 1).trim());
                rest = rest.slice(cut + 1).trim();
            }
            if (rest) out.push(rest);
        });
        return out;
    }

    function collect() {
        const blocks = [document.querySelector('.post-header h1')];
        body.querySelectorAll(BLOCKS).forEach(function (el) {
            if (!el.closest('pre')) blocks.push(el);
        });
        const list = [];
        blockCount = 0;
        blocks.forEach(function (el) {
            if (!el) return;
            const text = ownText(el);
            if (!text) return;
            blockCount += 1;
            chunks(text).forEach(function (c) { list.push({ el: el, text: c, block: blockCount }); });
        });
        return list;
    }

    function mark(el) {
        const old = body.closest('article').querySelector('.listen-current');
        if (old === el) return;
        if (old) old.classList.remove('listen-current');
        if (!el) return;
        el.classList.add('listen-current');
        const r = el.getBoundingClientRect();
        if (r.top < 0 || r.bottom > window.innerHeight) {
            const smooth = !window.matchMedia('(prefers-reduced-motion: reduce)').matches;
            el.scrollIntoView({ block: 'center', behavior: smooth ? 'smooth' : 'auto' });
        }
    }

    function render() {
        playButton.textContent = state === 'playing' ? label.pause : (state === 'paused' ? label.resume : label.play);
        playButton.setAttribute('aria-pressed', state === 'playing' ? 'true' : 'false');
        stopButton.hidden = state === 'stopped';
        progress.textContent = state === 'stopped' || !items ? '' : items[index].block + ' / ' + blockCount;
    }

    function cancel() {
        generation += 1;
        synth.cancel();
    }

    function speak() {
        if (index >= items.length) {
            stop();
            return;
        }
        const item = items[index];
        mark(item.el);
        render();
        const u = new SpeechSynthesisUtterance(item.text);
        u.lang = locales[lang] || lang;
        u.voice = voices.find(function (v) { return v.name === voiceSelect.value; }) || null;
        u.rate = Number(rateSelect.value);
        const mine = generation;
        u.onend = function () {
            if (mine !== generation || state !== 'playing') return;
            index += 1;
            speak();
        };
        u.onerror = function (e) {
            // "interrupted" and "canceled" are our own cancel(); anything
            // else skips the sentence rather than stalling on it.
            if (mine !== generation || e.error === 'interrupted' || e.error === 'canceled') return;
            index += 1;
            speak();
        };
        synth.speak(u);
    }

    function play() {
        if (!items) items = collect();
        if (items.length === 0) return;
        cancel();
        state = 'playing';
        speak();
    }

    function pause() {
        cancel();
        state = 'paused';
        render();
    }

    function stop() {
        cancel();
        state = 'stopped';
        index = 0;
        mark(null);
        render();
    }

    playButton.addEventListener('click', function () {
        if (state === 'playing') pause();
        else play();
    });
    stopButton.addEventListener('click', stop);
    function restart() {
        save();
        if (state === 'playing') play();
    }
    rateSelect.addEventListener('change', restart);
    voiceSelect.addEventListener('change', restart);
    // Speech outlives the page in some browsers; leaving the post ends it.
    window.addEventListener('pagehide', cancel);

    loadVoices();
    if (typeof synth.addEventListener === 'function') synth.addEventListener('voiceschanged', loadVoices);
    render();
}());

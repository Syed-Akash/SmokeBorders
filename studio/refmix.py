"""Sound for the new editing style (owner, 7 Dec 2026, after "the sound effects are hell on ears" and "the music is trash").
Rules taken from the guides, not invented:
  - SFX Kit (github.com/wyzowl/sfx-kit, CC0): soft variants for voiceover-led videos; place each sound at
    (moment - sync.at); at 0 dB a medium effect peaks a few dB under a voice at -16 LUFS; lower it by its
    under_voiceover_db where it overlaps speech; never bass-heavy sounds, stings or rings over speech.
  - video-talkcraft's sound discipline (read, not used as code; its licence is noncommercial): few and precise,
    never two sounds at the same moment, no heavy slams and no closing dings, a light sound or none on plain cuts,
    each sound matched to the action (pen for a pen, paper for paper, a pop for something appearing).
  - Music: real composed tracks (music/lib, Kevin MacLeod, CC BY 3.0, credited in the description), one per mood,
    set under the voice and ducked further while he speaks (the mix command does the ducking).
Measured against the owner's reference video: its music and effects sit about 5 dB under the voice between words."""
import os, json
import numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.environ.get('SFX_KIT', os.path.join(HERE, 'sfx-kit'))
LIB = os.path.join(HERE, 'music', 'lib')
_meta, _cache = None, {}

def meta():
    global _meta
    if _meta is None: _meta = {s['id']: s for s in json.load(open(os.path.join(KIT, 'sounds.json')))['sounds']}
    return _meta

def load(path, sr):
    k = (path, sr)
    if k not in _cache:
        a, r = sf.read(path, dtype='float32', always_2d=True); a = a.mean(axis=1)
        if r != sr: a = np.interp(np.linspace(0, len(a) - 1, int(len(a) * sr / r)), np.arange(len(a)), a).astype(np.float32)
        _cache[k] = a
    return _cache[k]

def db(x): return 20 * np.log10(np.sqrt(np.mean(np.square(x))) + 1e-9)

# ---------------------------------------------------------------- which sound for which moment
def cues(scenes):
    """[(time, sound id, trim dB)] for the shots. Every sound answers something visible."""
    out = []
    prev = None
    for e in scenes:
        k, t0 = e.get('shot'), e['t']
        if k in (None, 'off'): continue
        mine = []
        if prev and prev != k: mine.append((t0 + .08, 'whoosh-fast-soft', -8))   # a light air move only when the kind of picture changes
        if k == 'table':
            for it in e.get('items', []):
                a = it.get('at', 0) or 0
                if it.get('k') == 'cal': mine.append((t0 + a + .1, 'props-page-turn', -4))
                elif it.get('k') in ('paper', 'ledger', 'photo', 'clip', 'cheque', 'card') and a > 0: mine.append((t0 + a, 'foley-paper-touch', -4))
                if it.get('k') == 'paper' and it.get('hl'): mine.append((t0 + a + (it.get('hlAt') if it.get('hlAt') is not None else .6), 'writing-highlighter', -2))
                if it.get('sign'): mine.append((t0 + a + it['sign'].get('at', 1), 'writing-pen-write', -2))
                if it.get('stamp'): mine.append((t0 + a + it.get('stampAt', 2), 'impact-light-firm', -2))
                if it.get('k') == 'cheque': mine.append((t0 + a + it.get('at', .5), 'writing-pen-write', -2))
                if it.get('k') == 'ledger':
                    for r in it.get('rows', []):
                        if r.get('now') is not None or r.get('nowWord'): mine.append((t0 + (r.get('nowAt') if r.get('nowAt') is not None else 3), 'writing-marker-draw', -3))
                        elif r.get('hl'): mine.append((t0 + r.get('at', 0) + 1.2, 'data-number-land', -4))
            for g in [g for g in e.get('tags', []) if g.get('kind') == 'big'][:1]: mine.append((t0 + g.get('at', 0), 'pop-medium-in', -4))
        elif k == 'stage':
            for f in e.get('figs', [])[:1]: mine.append((t0 + f.get('at', 0) + .05, 'whoosh-medium-soft', -5))
            if e.get('spot'): mine.append((t0 + e['spot'].get('at', 0), 'mechanical-switch-heavy', -6))   # a spotlight switching on
            for p in e.get('props', [])[:1]: mine.append((t0 + p.get('at', 0), 'money-coin-drop' if p.get('k') == 'cash' else 'pop-small-in', -4))
            for g in [g for g in e.get('tags', []) if g.get('kind') == 'big'][:1]: mine.append((t0 + g.get('at', 0), 'impact-light-firm', -3))
        elif k == 'sat':
            if e.get('cloudIn'): mine.append((t0 + .5, 'whoosh-slow-soft', -4))
            for r in e.get('routes', [])[:1]: mine.append((t0 + r.get('at', 0) + .4, 'whoosh-slow-soft', -3))
            for g in [g for g in e.get('tags', []) if g.get('kind') != 'big'][:1]: mine.append((t0 + g.get('at', 0), 'pop-small-in', -5))
        elif k == 'doc': mine.append((t0 + .15, 'foley-paper-touch', -4))
        out += sorted(mine)[:3]; prev = k
    # never two sounds at the same moment: keep the earlier one when two fall within 0.35 s
    out.sort(); keep = []
    for c in out:
        if keep and c[0] - keep[-1][0] < .35: continue
        keep.append(c)
    return keep

# ---------------------------------------------------------------- the effects track
def sfx_track(cs, total, sr, speech, voice_db, under_voice=7.0):
    """speech: boolean array at sr marking where the narrator talks. voice_db: the narration's RMS while talking.
    At 0 dB the kit's medium effect is about -20.5 LUFS; it is placed `under_voice` dB under the voice."""
    out = np.zeros(int((total + 2) * sr), np.float32); M = meta(); base = (voice_db - under_voice) - (-20.5)
    for t, sid, trim in cs:
        s = M.get(sid)
        if not s: continue
        a = load(os.path.join(KIT, s['file']), sr); start = int(max(0, t - s['sync']['at']) * sr)
        on, off = start + int(s['timing']['onset'] * sr), start + int(s['timing']['body_end'] * sr)
        talking = speech[min(on, len(speech) - 1):min(off, len(speech))].any() if on < len(speech) else False
        g = base + trim + (s['under_voiceover_db'] if talking else 0)
        seg = a * 10 ** (g / 20); j = min(len(out), start + len(seg)); out[start:j] += seg[:j - start]
    return out

# ---------------------------------------------------------------- the music track
MOOD_TRACKS = {'lastword': {'uneasy': 'investigations', 'clock': 'night_vigil', 'tension': 'hidden_agenda', 'war': 'interloper',
                            'grief': 'long_note_two', 'hope': 'long_note_two', 'dark': 'lightless_dawn'},
               'smoke': {'uneasy': 'night_vigil', 'clock': 'investigations', 'tension': 'hidden_agenda', 'war': 'dark_times',
                         'grief': 'long_note_two', 'hope': 'long_note_two', 'dark': 'lightless_dawn'}}

def credits(moods, brand, story=None):
    """The description's music credit lines for the tracks this video uses."""
    meta_ = json.load(open(os.path.join(LIB, 'SOURCES.json'))); seen = []
    for _, m in moods:
        p = track_for(brand, m, story); k = os.path.basename(p).rsplit('.', 1)[0] if p else None
        if k in meta_ and meta_[k]['credit'] not in seen: seen.append(meta_[k]['credit'])
    return seen

def track_for(brand, mood, story=None):
    m = (story or {}).get('musicMap', {}).get(mood) or MOOD_TRACKS.get(brand, MOOD_TRACKS['lastword']).get(mood) or 'investigations'
    for ext in ('mp3', 'ogg', 'oga', 'wav'):
        p = os.path.join(LIB, m + '.' + ext)
        if os.path.exists(p): return p
    have = [f for f in os.listdir(LIB) if f.rsplit('.', 1)[-1] in ('mp3', 'ogg', 'oga', 'wav')] if os.path.isdir(LIB) else []
    return os.path.join(LIB, sorted(have)[0]) if have else None

def decode(path, sr):
    import subprocess
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()

def music_track(moods, total, sr, brand, voice_db, under_voice=10.0, story=None):
    """One real track per mood section, looped with crossfades where a section is longer than the track, faded at every
    change, levelled so its RMS sits `under_voice` dB under the narration (ducked further while he talks)."""
    n = int((total + 2) * sr); out = np.zeros(n, np.float32); bounds = list(moods) + [(total + 1, None)]
    used = {}
    for (s0, m), (s1, _) in zip(bounds, bounds[1:]):
        p = track_for(brand, m, story)
        if not p: continue
        a = used.get(p)
        if a is None: a = decode(p, sr); a = a / (10 ** (db(a[a != 0]) / 20) + 1e-9) * 10 ** ((voice_db - under_voice) / 20); used[p] = a
        L = int((s1 - s0 + 3) * sr); xf = int(3 * sr); seg = a[int(min(len(a) * .1, 8 * sr)):].copy()   # skip a slow intro
        while len(seg) < L:   # loop the track with a 3 s crossfade
            r = np.linspace(0, 1, xf, dtype=np.float32); join = seg[-xf:] * (1 - r) + a[:xf] * r; seg = np.concatenate([seg[:-xf], join, a[xf:]])
        seg = seg[:L].copy()
        f = int(2.5 * sr); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
        i = int(max(0, s0 - 1) * sr); j = min(n, i + L); out[i:j] += seg[:j - i]
    return out

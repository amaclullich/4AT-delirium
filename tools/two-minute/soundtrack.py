"""Build the timeline and the full soundtrack for 'Delirium in 2 minutes'.

Inputs:  clips.json and clips/*.wav from narrate.py
Outputs: out/timeline.json  (chapters, narration clips, word onsets, sound cues)
         out/soundtrack.wav (48 kHz stereo, before loudness normalisation)

Everything here is deterministic: the music is synthesised from a fixed chord
plan and a seeded random generator, so re-running gives the same file.
"""
import json, math, pathlib
import numpy as np, soundfile as sf
from scipy.signal import resample_poly, fftconvolve, butter, sosfilt
from script import CHAPTERS, CAPTION

HERE = pathlib.Path(__file__).parent
OUT = HERE / 'out'
OUT.mkdir(exist_ok=True)
SR = 48000
DUR = 120.0

# ---------------------------------------------------------------- timeline
meta = json.load(open(HERE / 'clips.json'))
clips = meta['clips']
TITLE = 2.8          # music-only title card before the first words
GAP = 0.35           # between sentences in a chapter
GAP_LIST = 0.22      # between the four 4AT items
GAP_END = 0.45       # between the three closing lines
GAP_CH = 0.75        # between chapters

t = TITLE
timeline_clips, chapters = [], []
for ci, ch in enumerate(CHAPTERS):
    ch_clips = [c for c in clips if c['ch'] == ch['id']]
    if ci:
        t += GAP_CH
    ch_start = t
    for k, c in enumerate(ch_clips):
        if k:
            t += GAP_LIST if c['id'] in ('5c', '5d', '5e') else GAP_END if ch['id'] == 'summary' else GAP
        cap = c['text']
        for key, val in CAPTION.items():
            cap = cap.replace('{' + key + '}', val)
        words = [[w, round(t + f * c['dur'], 3)] for w, f in c['words']]
        timeline_clips.append(dict(id=c['id'], ch=ci, start=round(t, 3), end=round(t + c['dur'], 3), cap=cap, words=words))
        t += c['dur']
    chapters.append(dict(id=ch['id'], title=ch['title'], voice=round(ch_start, 3), src=ch['src']))
speech_end = t
if speech_end > DUR - 2.0:
    raise SystemExit(f'narration ends at {speech_end:.2f} s: too long for {DUR} s')
# a chapter's visuals start a little before its first words
for i, ch in enumerate(chapters):
    ch['start'] = 0.0 if i == 0 else round(ch['voice'] - 0.45, 3)
chapters[0]['start'] = round(TITLE - 0.35, 3)   # title card hands over just before the first words

def clip(cid):
    return next(c for c in timeline_clips if c['id'] == cid)

def word_t(cid, word, nth=0):
    hits = [w for w in clip(cid)['words'] if w[0].lower().strip('.,;:') == word.lower()]
    return hits[nth][1]

# sound cues, all derived from narration timing
events = [dict(type='swell', t=0.0)]
for ch in chapters[1:]:
    events.append(dict(type='whoosh', t=ch['start']))
events += [dict(type='pulse', t=word_t('2a', 'nearly')),
           dict(type='pulse', t=word_t('3b', 'twice')),
           dict(type='pulse', t=word_t('4a', 'two')),
           dict(type='pulse', t=word_t('7b', 'four'))]
for cid in ('5b', '5c', '5d', '5e'):
    events.append(dict(type='tick', t=clip(cid)['start']))
for w in ('medicines', 'infection', 'pain', 'dehydration', 'bladder', 'metabolic'):
    events.append(dict(type='tick', t=word_t('6c', w)))
for w in ('glasses', 'drinks', 'sleep', 'mobility', 'familiar'):
    events.append(dict(type='tick', t=word_t('7a', w), soft=True))
events.append(dict(type='chime', t=clip('8a')['start'] - 0.1))
events.sort(key=lambda e: e['t'])

# ---------------------------------------------------------------- narration track
N = int(DUR * SR)
voice = np.zeros(N)
for c in timeline_clips:
    x, sr = sf.read(HERE / 'clips' / f"{c['id']}.wav")
    x = resample_poly(x, SR // 8000, sr // 8000)          # 24 kHz -> 48 kHz
    f = int(0.005 * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
    i = int(round(c['start'] * SR))
    voice[i:i + len(x)] += x[:max(0, N - i)]
# gentle clean-up: high-pass at 80 Hz and a light presence lift around 3 kHz
voice = sosfilt(butter(2, 80, 'highpass', fs=SR, output='sos'), voice)
presence = sosfilt(butter(2, [2200, 4500], 'bandpass', fs=SR, output='sos'), voice)
voice = voice + 0.18 * presence
speech_rms = np.sqrt(np.mean(voice[np.abs(voice) > 1e-4] ** 2))
voice *= 10 ** (-20 / 20) / speech_rms                     # speech at about -20 dBFS RMS

# ---------------------------------------------------------------- music
rng = np.random.default_rng(20250925)
def hz(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)
NOTE = {n: i for i, n in enumerate(['C', 'C#', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'Ab', 'A', 'Bb', 'B'])}
def m(name):  # 'D3' -> midi
    return 12 * (int(name[-1]) + 1) + NOTE[name[:-1]]

# chord plan: minor and unsettled while the problem is described, brighter from the 4AT onwards
A = [('D2', ['D3', 'F3', 'A3', 'E4']), ('Bb1', ['D3', 'F3', 'A3', 'C4']), ('G1', ['D3', 'F3', 'Bb3', 'C4']), ('A1', ['D3', 'E3', 'G3', 'C#4'])]
B = [('F2', ['C3', 'F3', 'A3', 'G4']), ('C2', ['C3', 'E3', 'G3', 'D4']), ('D2', ['C3', 'F3', 'A3', 'E4']), ('Bb1', ['D3', 'F3', 'A3', 'C4'])]
C = [('Bb1', ['D3', 'F3', 'A3', 'D4']), ('C2', ['C3', 'F3', 'G3', 'E4']), ('F2', ['C3', 'F3', 'A3', 'G4'])]
t_4at = next(ch['start'] for ch in chapters if ch['id'] == '4at')
t_sum = next(ch['start'] for ch in chapters if ch['id'] == 'summary')
plan = []
def lay(section, t0, t1, length=4.8):
    n = max(1, round((t1 - t0) / length))
    step = (t1 - t0) / n
    for k in range(n):
        plan.append((t0 + k * step, t0 + (k + 1) * step, section[k % len(section)]))
lay(A, 0.0, t_4at)
lay(B, t_4at, t_sum)
lay(C, t_sum, DUR - 3.0, length=(DUR - 3.0 - t_sum) / 3)
plan[-1] = (plan[-1][0], DUR, plan[-1][2])

tt = np.arange(N) / SR
pad = np.zeros((N, 2))
sub = np.zeros(N)
def env(n, att, rel, sr=SR):
    e = np.ones(n)
    a, r = int(att * sr), int(rel * sr)
    e[:a] = np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    e[-r:] *= np.cos(np.linspace(0, np.pi / 2, r)) ** 2
    return e
for (t0, t1, (root, tones)) in plan:
    i0 = int(t0 * SR); i1 = min(N, int((t1 + 1.6) * SR))       # overlap for a soft crossfade
    seg = tt[i0:i1] - t0
    e = env(i1 - i0, 1.4, 1.9)
    for j, name in enumerate(tones):
        f = hz(m(name))
        for d, pan in ((-0.07, 0.25), (0.0, 0.5), (0.08, 0.75)):   # three detuned voices, spread in stereo
            ff = f * 2 ** (d / 12)
            ph = rng.uniform(0, 2 * np.pi)
            w = np.zeros_like(seg)
            for h in range(1, 6):                                   # soft saw: few harmonics, steep roll-off
                w += np.sin(2 * np.pi * ff * h * seg + ph * h) / h ** 2.1
            w *= e * (0.8 + 0.2 * np.sin(2 * np.pi * 0.07 * seg + j))
            pad[i0:i1, 0] += w * math.cos(pan * math.pi / 2)
            pad[i0:i1, 1] += w * math.sin(pan * math.pi / 2)
    fr = hz(m(root))
    sub[i0:i1] += np.sin(2 * np.pi * fr * seg) * e

# sparse felt-piano notes on chord tones
piano = np.zeros((N, 2))
beat = 60 / 56
for (t0, t1, (root, tones)) in plan:
    k = 0
    while t0 + k * beat < t1:
        tn = max(0.0, t0 + k * beat + rng.uniform(-0.02, 0.02))
        k += 1
        if tn > DUR - 2.5 or rng.random() > 0.55:
            continue
        name = tones[rng.integers(len(tones))]
        f = hz(m(name) + 12 * rng.choice([1, 1, 2]))
        i0 = int(tn * SR); n = min(N - i0, int(3.2 * SR))
        s = np.arange(n) / SR
        note = sum(a * np.sin(2 * np.pi * f * h * (1 + 0.0004 * h * h) * s) * np.exp(-s * (2.2 + 1.4 * h))
                   for h, a in ((1, 1.0), (2, 0.35), (3, 0.14), (4, 0.06)))
        note *= np.minimum(1, s / 0.006) * rng.uniform(0.45, 0.85)
        pan = rng.uniform(0.3, 0.7)
        piano[i0:i0 + n, 0] += note * math.cos(pan * math.pi / 2)
        piano[i0:i0 + n, 1] += note * math.sin(pan * math.pi / 2)

def norm(x, db):
    return x * 10 ** (db / 20) / (np.sqrt(np.mean(x ** 2)) + 1e-12)
music = norm(pad, -31.5) + norm(piano, -36.5) + norm(np.stack([sub, sub], 1), -37.5)
music = sosfilt(butter(2, 3800, 'lowpass', fs=SR, output='sos'), music, axis=0)

# synthetic hall reverb: decaying stereo noise, darker as it decays
ir_n = int(2.8 * SR)
it = np.arange(ir_n) / SR
ir = rng.standard_normal((ir_n, 2)) * np.exp(-it * 6.9 / 2.6)[:, None]
ir = sosfilt(butter(1, 3000, 'lowpass', fs=SR, output='sos'), ir, axis=0)
ir[: int(0.018 * SR)] = 0
ir /= np.sqrt(np.sum(ir ** 2, axis=0))
wet = np.stack([fftconvolve(music[:, c], ir[:, c])[:N] for c in range(2)], 1)
music = 0.62 * music + 0.55 * wet

# arc: fade in, sit under the narration, open up at the end
arc = np.interp(tt, [0, 2.2, TITLE + 0.5, speech_end, speech_end + 0.8, DUR - 2.6, DUR],
                [0.0, 1.0, 0.8, 0.8, 1.15, 1.15, 0.0])
music *= arc[:, None]

# duck the music under speech: 10 ms blocks, fast attack, slow release
B = int(0.01 * SR)
nb = N // B + 1
lev = np.array([np.max(np.abs(voice[i * B:(i + 1) * B])) if i * B < N else 0 for i in range(nb)])
act = np.convolve(lev > 0.01, np.ones(5), 'same') > 0
g_b = np.empty(nb); cur = 1.0
for i in range(nb):
    target = 10 ** (-7 / 20) if act[i] else 1.0
    cur = target + (cur - target) * (math.exp(-0.01 / 0.08) if target < cur else math.exp(-0.01 / 0.45))
    g_b[i] = cur
g = np.interp(np.arange(N), np.arange(nb) * B + B / 2, g_b)
music *= g[:, None]

# ---------------------------------------------------------------- sound cues
sfx = np.zeros((N, 2))
def put(x, t0, db, pan=0.5):
    i = int(t0 * SR)
    if i >= N:
        return
    x = x * 10 ** (db / 20) / (np.max(np.abs(x)) + 1e-12)
    f = int(0.02 * SR); x[-f:] *= np.linspace(1, 0, f)
    x = x[: N - i]
    sfx[i:i + len(x), 0] += x * math.cos(pan * math.pi / 2)
    sfx[i:i + len(x), 1] += x * math.sin(pan * math.pi / 2)
def whoosh():
    n = int(0.9 * SR); s = np.arange(n) / SR
    noise = rng.standard_normal(n)
    low = sosfilt(butter(2, [250, 800], 'bandpass', fs=SR, output='sos'), noise)
    high = sosfilt(butter(2, [1100, 3200], 'bandpass', fs=SR, output='sos'), noise)
    k = np.clip(s / 0.9, 0, 1)
    return (low * (1 - k) + 0.6 * high * k) * np.sin(np.pi * k) ** 2
def tick(soft=False):
    n = int(0.12 * SR); s = np.arange(n) / SR
    f = 1250 if not soft else 980
    x = np.sin(2 * np.pi * f * s) * np.exp(-s / 0.018) + 0.35 * np.sin(2 * np.pi * 2 * f * s) * np.exp(-s / 0.008)
    return x * np.minimum(1, s / 0.0015)
def pulse():
    n = int(1.4 * SR); s = np.arange(n) / SR
    x = np.sin(2 * np.pi * 73 * s) * np.exp(-s / 0.45) + 0.5 * np.sin(2 * np.pi * 146 * s) * np.exp(-s / 0.25)
    return x * np.minimum(1, s / 0.012)
def chime():
    n = int(3.5 * SR); s = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * s) * np.exp(-s / d) for f, a, d in ((698.46, 1, 1.4), (1046.5, 0.5, 1.0), (1396.9, 0.25, 0.7), (2093, 0.08, 0.4)))
    return x * np.minimum(1, s / 0.004)
def swell():
    n = int(2.6 * SR); s = np.arange(n) / SR
    x = sosfilt(butter(2, [180, 900], 'bandpass', fs=SR, output='sos'), rng.standard_normal(n))
    return x * np.sin(np.pi * s / 2.6) ** 2
for e in events:
    if e['type'] == 'whoosh': put(whoosh(), e['t'] - 0.45, -31)
    elif e['type'] == 'tick': put(tick(e.get('soft')), e['t'], -33 if e.get('soft') else -30, pan=0.55)
    elif e['type'] == 'pulse': put(pulse(), e['t'] - 0.02, -27)
    elif e['type'] == 'chime': put(chime(), e['t'], -29)
    elif e['type'] == 'swell': put(swell(), 0.0, -34)

mix = np.stack([voice, voice], 1) + music + sfx
peak = np.max(np.abs(mix))
if peak > 0.98:
    mix *= 0.98 / peak
sf.write(OUT / 'soundtrack.wav', mix.astype(np.float32), SR, subtype='FLOAT')
sf.write(OUT / 'stem_voice.wav', voice.astype(np.float32), SR, subtype='FLOAT')
sf.write(OUT / 'stem_music.wav', music.astype(np.float32), SR, subtype='FLOAT')

json.dump(dict(duration=DUR, title=TITLE, speechEnd=round(speech_end, 3), chapters=chapters,
               clips=timeline_clips, events=events, voice=meta['voice']),
          open(OUT / 'timeline.json', 'w'), ensure_ascii=False, indent=1)
print(f'speech ends {speech_end:.2f} s; chapters at', [ch['start'] for ch in chapters])
print(f'events {len(events)}; mix peak before limit {peak:.3f}')

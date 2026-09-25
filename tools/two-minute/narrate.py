"""Synthesise each narration clip with Kokoro TTS and record durations and word onsets.

Usage: python3 narrate.py [voice] [speed]   (default: bf_emma 0.92)
Needs models/kokoro-v1.0.onnx and models/voices-v1.0.bin (see fetch-assets.sh).
"""
import json, re, sys, pathlib
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
from script import CHAPTERS, IPA

HERE = pathlib.Path(__file__).parent
MODEL = HERE / 'models'
VOICE, SPEED, LANG = (sys.argv[1] if len(sys.argv) > 1 else 'bf_emma'), float(sys.argv[2]) if len(sys.argv) > 2 else 0.92, 'en-gb'
k = Kokoro(str(MODEL / 'kokoro-v1.0.onnx'), str(MODEL / 'voices-v1.0.bin'))

def ipa_of(text):
    out = []
    for part in re.split(r'(\{[^}]+\})', text):
        if not part.strip():
            continue
        if part.startswith('{'):
            out.append(IPA[part[1:-1]])
        else:
            out.append(k.tokenizer.phonemize(part, LANG).strip())
    s = ' '.join(out)
    return re.sub(r'\s+([.,;:!?])', r'\1', s)

PAUSE = {',': 4, ';': 5, ':': 5, '.': 7, '?': 7}
def word_onsets(text):
    """Estimate each word's onset as a fraction of the clip, from phoneme length plus punctuation pauses."""
    words = re.findall(r'\{[^}]+\}[.,;:]?|[^\s]+', text)
    weights = []
    for w in words:
        core = w.rstrip('.,;:?')
        tail = w[len(core):]
        ipa = IPA[core[1:-1]] if core.startswith('{') else k.tokenizer.phonemize(core, LANG)
        weights.append((core.strip('{}'), len(ipa.replace(' ', '').replace('ˈ', '').replace('ˌ', '')), sum(PAUSE.get(c, 0) for c in tail)))
    total = sum(a + b for _, a, b in weights)
    acc, res = 0, []
    for word, a, b in weights:
        res.append([word, round(acc / total, 4)])
        acc += a + b
    return res

outdir = HERE / 'clips'
outdir.mkdir(exist_ok=True)
meta = []
for ch in CHAPTERS:
    for cid, text in ch['clips']:
        ipa = ipa_of(text)
        audio, sr = k.create(ipa, voice=VOICE, speed=SPEED, lang=LANG, is_phonemes=True)
        sf.write(outdir / f'{cid}.wav', audio, sr)
        meta.append(dict(id=cid, ch=ch['id'], dur=round(len(audio) / sr, 3), text=text, ipa=ipa, words=word_onsets(text)))
        if '{' in text:
            print(f'{cid}: {ipa}')
json.dump(dict(voice=VOICE, speed=SPEED, sr=sr, clips=meta), open(HERE / 'clips.json', 'w'), ensure_ascii=False, indent=1)
tot = sum(m['dur'] for m in meta)
words = sum(len(m['words']) for m in meta)
print(f'voice {VOICE} speed {SPEED}: speech {tot:.1f} s, {words} words, {words / tot * 60:.0f} wpm')
for m in meta:
    print(f"  {m['id']:3} {m['dur']:5.2f}s  {m['text'][:70]}")

"""Master soundtrack.wav to -16 LUFS / -1.5 dBTP and encode AAC for the page and the MP4."""
import json, os, re, subprocess, pathlib
try:
    import imageio_ffmpeg
    FF = os.environ.get('FFMPEG') or imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FF = os.environ.get('FFMPEG', 'ffmpeg')
OUT = pathlib.Path(__file__).parent / 'out'
pre = 'alimiter=limit=0.708:attack=4:release=80:level=0'
target = 'I=-16:TP=-1.5:LRA=11'
p1 = subprocess.run([FF, '-hide_banner', '-nostats', '-i', OUT / 'soundtrack.wav', '-af', f'{pre},loudnorm={target}:print_format=json', '-f', 'null', '-'],
                    capture_output=True, text=True).stderr
m = json.loads(re.search(r'\{[^{}]*"input_i"[^{}]*\}', p1, re.S).group(0))
af = (f"{pre},loudnorm={target}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
      f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
subprocess.run([FF, '-hide_banner', '-loglevel', 'error', '-y', '-i', OUT / 'soundtrack.wav', '-af', af, '-ar', '48000', '-c:a', 'pcm_s16le', OUT / 'master.wav'], check=True)
subprocess.run([FF, '-hide_banner', '-loglevel', 'error', '-y', '-i', OUT / 'master.wav', '-c:a', 'libmp3lame', '-b:a', '128k', OUT / 'soundtrack-web.mp3'], check=True)
subprocess.run([FF, '-hide_banner', '-loglevel', 'error', '-y', '-i', OUT / 'master.wav', '-c:a', 'aac', '-b:a', '192k', OUT / 'soundtrack-video.m4a'], check=True)
chk = subprocess.run([FF, '-hide_banner', '-nostats', '-i', OUT / 'master.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
print('pass 1 input:', {k: m[k] for k in ('input_i', 'input_tp', 'input_lra')})
print('master:', ' | '.join(l.strip() for l in chk.splitlines()[-12:] if re.search(r'I:|LRA:|Peak:', l)))
for f in ('master.wav', 'soundtrack-web.mp3', 'soundtrack-video.m4a'):
    print(f, (OUT / f).stat().st_size // 1024, 'KB')

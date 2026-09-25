"""Assemble ../../delirium-in-2-minutes.html from template.html: fonts, timeline and soundtrack embedded in one file."""
import base64, json, pathlib
HERE = pathlib.Path(__file__).parent
REPO = HERE.parent.parent
b64 = lambda p: base64.b64encode(p.read_bytes()).decode()
fonts = (
  '@font-face{font-family:"Source Serif 4";font-style:normal;font-weight:400 700;font-display:block;src:url(data:font/woff2;base64,%s) format("woff2")}\n'
  '@font-face{font-family:"Source Serif 4";font-style:italic;font-weight:400 700;font-display:block;src:url(data:font/woff2;base64,%s) format("woff2")}\n'
  '@font-face{font-family:"Atkinson Hyperlegible Next";font-style:normal;font-weight:200 800;font-display:block;src:url(data:font/woff2;base64,%s) format("woff2")}'
) % tuple(b64(HERE / 'fonts' / f) for f in ('sourceserif4.woff2', 'sourceserif4-italic.woff2', 'atkinson-next.woff2'))
tl = json.loads((HERE / 'out' / 'timeline.json').read_text())
tl_json = json.dumps(tl, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
audio = 'data:audio/mpeg;base64,' + b64(HERE / 'out' / 'soundtrack-web.mp3')
src = (HERE / 'template.html').read_text()
for marker in ('/*FONTS*/', '/*TIMELINE*/', '/*AUDIO*/'):
    assert src.count(marker) == 1, marker
out = src.replace('/*FONTS*/', fonts).replace('/*TIMELINE*/', tl_json).replace('/*AUDIO*/', audio)
(REPO / 'delirium-in-2-minutes.html').write_text(out)
print(f'wrote delirium-in-2-minutes.html ({len(out) / 1e6:.2f} MB)')

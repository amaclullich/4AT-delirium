// Renders one of the explainer pages to an MP4, frame by frame, with optional soundtrack.
// Every frame comes from the page's own timeline (window.__seek), so the video
// matches the HTML exactly, whatever the speed of the machine.
//
// Usage:
//   node tools/render-video.js <page.html> <seconds> <output.mp4> [soundtrack.m4a] [--workers=4]
// Examples:
//   node tools/render-video.js delirium-in-45-seconds.html 45 delirium-in-45-seconds.mp4
//   node tools/render-video.js delirium-in-2-minutes.html 120 delirium-in-2-minutes.mp4 tools/soundtrack/out/soundtrack-video.m4a
// Needs: Playwright with Chromium (npm install playwright), and ffmpeg with libx264
//        on PATH or named in the FFMPEG environment variable.
const fs = require('fs');
const os = require('os');
const path = require('path');
const { pathToFileURL } = require('url');
const { spawn } = require('child_process');
const { chromium } = require('playwright');

const args = process.argv.slice(2).filter(a => !a.startsWith('--'));
const opt = Object.fromEntries(process.argv.slice(2).filter(a => a.startsWith('--')).map(a => a.slice(2).split('=')));
const [pageArg, secondsArg, outArg, audioArg] = args;
if (!pageArg || !secondsArg || !outArg) {
  console.error('Usage: node tools/render-video.js <page.html> <seconds> <output.mp4> [soundtrack.m4a] [--workers=4]');
  process.exit(2);
}
const FFMPEG = process.env.FFMPEG || 'ffmpeg';
const FPS = 30, WIDTH = 1920, HEIGHT = 1080;
const frames = Math.round(Number(secondsArg) * FPS);
const workers = Math.max(1, Number(opt.workers || 4));
const out = path.resolve(outArg);
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'render-'));

function run(argv, input) {
  return new Promise((resolve, reject) => {
    const p = spawn(FFMPEG, argv, { stdio: [input ? 'pipe' : 'ignore', 'inherit', 'inherit'] });
    p.on('close', code => (code === 0 ? resolve() : reject(new Error(`ffmpeg exited with ${code}`))));
    if (input) input(p);
  });
}

async function renderRange(browser, from, to, file) {
  const page = await browser.newPage({ viewport: { width: WIDTH, height: HEIGHT }, deviceScaleFactor: 1 });
  await page.goto(pathToFileURL(path.resolve(pageArg)).href + '?capture');
  await page.waitForFunction(() => window.__ready === true);
  await run(['-hide_banner', '-loglevel', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-',
    '-c:v', 'libx264', '-preset', 'slow', '-tune', 'animation', '-crf', '18', '-x264-params', 'aq-mode=3',
    '-pix_fmt', 'yuv420p', file], async ff => {
    for (let i = from; i < to; i++) {
      await page.evaluate(t => window.__seek(t), i / FPS);
      const png = await page.screenshot({ type: 'png' });
      if (!ff.stdin.write(png)) await new Promise(r => ff.stdin.once('drain', r));
      if ((i - from) % 300 === 0) console.log(`frames ${from}-${to - 1}: at ${i}`);
    }
    ff.stdin.end();
  });
  await page.close();
}

(async () => {
  const browser = await chromium.launch();
  const per = Math.ceil(frames / workers), parts = [];
  for (let w = 0; w < workers; w++) {
    const from = w * per, to = Math.min(frames, from + per);
    if (from < to) parts.push({ from, to, file: path.join(tmp, `part${w}.mp4`) });
  }
  await Promise.all(parts.map(p => renderRange(browser, p.from, p.to, p.file)));
  await browser.close();
  fs.writeFileSync(path.join(tmp, 'parts.txt'), parts.map(p => `file '${p.file}'`).join('\n'));
  const mux = ['-hide_banner', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', path.join(tmp, 'parts.txt')];
  if (audioArg) mux.push('-i', path.resolve(audioArg), '-map', '0:v', '-map', '1:a', '-c:a', 'copy');
  mux.push('-c:v', 'copy', '-movflags', '+faststart', out);
  await run(mux);
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log(`Wrote ${out}`);
})().catch(e => { console.error(e); process.exit(1); });

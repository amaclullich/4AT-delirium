// Renders delirium-in-45-seconds.html to an MP4, one frame at a time.
// Every frame comes from the page's own timeline (window.__seek), so the video
// matches the HTML exactly, whatever the speed of the machine.
//
// Usage:  node tools/render-video.js [output.mp4]
// Needs:  Playwright with Chromium (npm install playwright), and ffmpeg with
//         libx264 on PATH or named in the FFMPEG environment variable.
const path = require('path');
const { pathToFileURL } = require('url');
const { spawn } = require('child_process');
const { chromium } = require('playwright');

const FPS = 30, DURATION = 45, WIDTH = 1920, HEIGHT = 1080;
const page_ = path.resolve(__dirname, '..', 'delirium-in-45-seconds.html');
const out = path.resolve(process.argv[2] || path.join(__dirname, '..', 'delirium-in-45-seconds.mp4'));

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: WIDTH, height: HEIGHT }, deviceScaleFactor: 1 });
  await page.goto(pathToFileURL(page_).href + '?capture');
  await page.waitForFunction(() => window.__ready === true);

  const ffmpeg = spawn(process.env.FFMPEG || 'ffmpeg', [
    '-hide_banner', '-loglevel', 'error', '-y',
    '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-',
    '-c:v', 'libx264', '-preset', 'slow', '-tune', 'animation', '-crf', '20',
    '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out,
  ], { stdio: ['pipe', 'inherit', 'inherit'] });

  const frames = FPS * DURATION;
  for (let i = 0; i < frames; i++) {
    await page.evaluate(t => window.__seek(t), i / FPS);
    const png = await page.screenshot({ type: 'png' });
    if (!ffmpeg.stdin.write(png)) await new Promise(r => ffmpeg.stdin.once('drain', r));
    if (i % 150 === 0) console.log(`frame ${i} of ${frames}`);
  }
  ffmpeg.stdin.end();
  const code = await new Promise(r => ffmpeg.on('close', r));
  await browser.close();
  if (code !== 0) { console.error(`ffmpeg exited with code ${code}`); process.exit(1); }
  console.log(`Wrote ${out}`);
})();

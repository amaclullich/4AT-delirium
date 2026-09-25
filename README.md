# 4AT-delirium
Collection of resources on the 4AT delirium assessment tool

## Interactive Tutorial

This repository includes a comprehensive interactive tutorial for learning and practicing the 4AT assessment.

### Getting Started

Simply open `tutorial.html` in any modern web browser to access:

- **Introduction**: Overview of the 4AT and what delirium is
- **Learn the 4AT**: Detailed explanation of all 4 components
  - Alertness (0-4 points)
  - AMT4 - Abbreviated Mental Test 4 (0-2 points)
  - Attention (0-2 points)
  - Acute Change or Fluctuating Course (0-4 points)
- **Practice Scenarios**: 4 realistic clinical scenarios to test your knowledge
- **Assessment Tool**: Interactive scoring tool with real-time calculation and interpretation
- **Reference Guide**: Quick reference for clinical use

### Features

- ✅ Fully interactive with real-time scoring
- ✅ Practice scenarios with detailed explanations
- ✅ Clinical pearls and key points
- ✅ Professional, responsive design
- ✅ Works offline - no internet connection required
- ✅ Mobile-friendly interface

### About the 4AT

The 4AT is a brief screening tool (< 2 minutes) designed for rapid assessment of delirium and cognitive impairment. It can be used in hospitals, care homes, and emergency departments.

**Score Interpretation:**
- **≥4 points**: Possible delirium ± cognitive impairment
- **1-3 points**: Possible cognitive impairment
- **0 points**: Delirium or severe cognitive impairment unlikely

### Usage

No installation required! Just:

1. Clone or download this repository
2. Open `tutorial.html` in your web browser
3. Start learning!

### References

The 4AT is freely available at: [www.the4at.com](https://www.the4at.com)

**Citation:** MacLullich AMJ, et al. (2014). 4AT Rapid Clinical Test For Delirium

## Delirium in 45 Seconds

`delirium-in-45-seconds.html` is a 45-second animated explainer for hospital staff. It makes the case for changing practice: delirium is common, serious and often missed, so test with the 4AT, look for the causes and support the person. Open the file in a browser; it works offline.

- **Seven chapters:** it's common, it's serious, it's often missed, test with the 4AT, find the causes, support the person, think delirium
- **Player:** play and pause, a draggable scrubber, speed from 0.5× to 2×, chapter buttons, full screen and keyboard shortcuts (press `?` to list them)
- **One timeline:** every frame is computed from the playback time, so scrubbing and frame-stepping are exact
- **Video file:** `delirium-in-45-seconds.mp4` is the same animation at 1920×1080, 30 fps, with no audio, for slides and social media
- **Sources:** each on-screen figure is referenced under "Transcript and sources" below the player

To re-render the video after editing the page, run `node tools/render-video.js` (needs Playwright with Chromium, and ffmpeg with libx264).

---

*This educational tool is for training purposes. The 4AT is a screening instrument and does not replace clinical judgment.*

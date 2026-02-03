# CLAUDE.md - AI Assistant Guide for 4AT-delirium

This document provides comprehensive guidance for AI assistants working with the 4AT-delirium codebase.

## Project Overview

**4AT-delirium** is an interactive educational web application for teaching healthcare professionals the 4AT (4 'A's Test) - a clinical screening tool for rapid assessment of delirium and cognitive impairment.

### Key Facts
- **Purpose**: Training tool for healthcare professionals to learn delirium screening
- **Type**: Single-page static web application
- **Dependencies**: None (vanilla HTML/CSS/JavaScript)
- **Build Process**: None required
- **Deployment**: Open `tutorial.html` directly in any browser

## Codebase Structure

```
4AT-delirium/
├── CLAUDE.md          # This file - AI assistant guidance
├── README.md          # User-facing documentation
└── tutorial.html      # Complete application (single file)
```

This is a minimal, single-file application with no external dependencies. The entire application is contained in `tutorial.html`.

## Technology Stack

| Technology | Version | Purpose |
|------------|---------|---------|
| HTML5 | - | Document structure |
| CSS3 | - | Styling (embedded in `<style>` tag) |
| Vanilla JavaScript | ES6+ | Interactivity (embedded in `<script>` tag) |

### Browser Compatibility
- All modern browsers (Chrome, Firefox, Safari, Edge)
- Mobile-friendly (responsive design via viewport meta tag)
- Works offline (no external resources)

## File Architecture: tutorial.html

The single `tutorial.html` file is organized into three sections:

### 1. CSS Styles (Lines 7-276)
```
- Reset styles and body styling
- Container and header styles
- Navigation tab system (.nav-tabs, .nav-tab)
- Content sections (.section, .tab-content)
- Interactive elements (.option, .option-group)
- Score display and interpretation (.score-display, .interpretation)
- Utility classes (.info-box, .warning-box, .hidden)
- Animation keyframes (fadeIn)
- Progress bar styles
```

### 2. HTML Structure (Lines 278-755)
Five main tab sections:
1. **Introduction** (`#intro`) - Overview of 4AT and delirium
2. **Learn the 4AT** (`#learn`) - Detailed component explanations
3. **Practice** (`#practice`) - 4 clinical scenarios with answers
4. **Assessment Tool** (`#assess`) - Interactive scoring interface
5. **Reference** (`#reference`) - Quick reference guide and clinical pearls

### 3. JavaScript (Lines 757-900)
Core functions:
- `showTab(tabName)` - Tab navigation handling
- `selectOption(component, value)` - Records score selections
- `calculateScore()` - Computes total score
- `showInterpretation(score)` - Displays clinical recommendations
- `updateProgress()` - Updates progress bar
- `resetAssessment()` - Clears all selections
- `toggleAnswer(id)` - Shows/hides practice answers

**State Management:**
```javascript
let scores = {
    alertness: null,    // 0 or 4 points
    amt4: null,         // 0, 1, or 2 points
    attention: null,    // 0, 1, or 2 points
    change: null        // 0 or 4 points
};
```

## Development Workflow

### Getting Started
```bash
git clone <repository-url>
cd 4AT-delirium
# Open tutorial.html in your browser
```

### Making Changes
1. Edit `tutorial.html` directly in any text editor
2. Refresh browser to see changes
3. No compilation or build step required

### Testing Changes
Manual testing checklist:
- [ ] Navigate through all 5 tabs
- [ ] Verify tab switching animation works
- [ ] Test all interactive radio button selections
- [ ] Verify score calculation (total should range 0-12)
- [ ] Test reset functionality
- [ ] Check practice scenario show/hide answers
- [ ] Test responsive design at different screen widths
- [ ] Verify interpretation colors match score ranges

## Code Conventions

### CSS Conventions
- Use kebab-case for class names (e.g., `.nav-tab`, `.score-display`)
- Color scheme: Purple/blue gradient (#667eea to #764ba2)
- Interpretation colors:
  - Low risk (green): #d4edda background, #28a745 border
  - Moderate (yellow): #fff3cd background, #ffc107 border
  - High risk (red): #f8d7da background, #dc3545 border

### JavaScript Conventions
- Use camelCase for function and variable names
- Event handlers use `onclick` attributes in HTML
- Template literals for HTML string construction
- Simple state object for score tracking

### HTML Conventions
- Semantic HTML5 structure
- IDs for elements requiring JavaScript interaction
- Classes for styling

## Clinical Content Guidelines

When modifying educational content, maintain accuracy with the official 4AT:

### Scoring Rules
| Component | Score Options |
|-----------|---------------|
| Alertness | 0 (normal) or 4 (abnormal/agitated) |
| AMT4 | 0 (no errors), 1 (1 error), 2 (2+ errors/untestable) |
| Attention | 0 (7+ months), 1 (<7 months), 2 (untestable) |
| Acute Change | 0 (no) or 4 (yes) |

### Interpretation Thresholds
- **Score >= 4**: Possible delirium
- **Score 1-3**: Possible cognitive impairment
- **Score 0**: Delirium unlikely

### Reference
Official 4AT resource: https://www.the4at.com

## Common Tasks

### Adding a New Practice Scenario
1. Locate the `#practice` tab section (~line 511)
2. Copy an existing `.practice-scenario` div
3. Update scenario number, clinical picture, and answer
4. Add corresponding `toggleAnswer()` ID

### Modifying Score Interpretation
1. Find `showInterpretation()` function (~line 813)
2. Modify threshold conditions or recommendation text
3. Ensure interpretation class matches severity (`.low`, `.moderate`, `.high`)

### Updating Styles
1. All CSS is in the `<style>` tag (lines 7-276)
2. Gradient colors: `#667eea` and `#764ba2`
3. Maintain responsive design for mobile

### Adding a New Tab
1. Add nav button in `.nav-tabs` section
2. Create new `<div id="newtab" class="tab-content">` section
3. Tab switching is handled automatically by `showTab()`

## Important Notes

### What NOT to Change Without Clinical Review
- 4AT scoring criteria
- Score interpretation thresholds
- Clinical recommendations
- AMT4 questions

### Medical Disclaimer
This is an educational tool for training purposes. The 4AT is a screening instrument and does not replace clinical judgment.

## Troubleshooting

### Common Issues

**Tab not switching:**
- Check that `onclick="showTab('tabname')"` matches the tab div's ID
- Verify JavaScript has no syntax errors (check browser console)

**Score not calculating:**
- Ensure radio input `name` attribute matches scores object keys
- Check `selectOption()` is being called correctly

**Styles not applying:**
- Verify class names match between HTML and CSS
- Check for CSS specificity conflicts

## Version History

| Date | Change |
|------|--------|
| Dec 2025 | Initial tutorial implementation |
| Feb 2026 | Added CLAUDE.md documentation |

---

*For questions about the 4AT assessment tool itself, refer to the official resource at www.the4at.com*

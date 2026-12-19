const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const root = path.join(__dirname, '..');
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const css = fs.readFileSync(path.join(root, 'styles', 'mobile-wordcard-proportions.css'), 'utf8');

test('mobile WordCard proportion overrides load after the legacy card styles', () => {
  const link = '<link rel="stylesheet" href="./styles/mobile-wordcard-proportions.css">';
  assert.ok(html.includes(link));
  assert.ok(html.indexOf(link) > html.indexOf('./styles/secondary-card-view.css'));
});

test('mobile WordCard proportions are limited to the phone breakpoint', () => {
  const cleanCss = css.replace(/\/\*[\s\S]*?\*\//g, '');
  assert.match(cleanCss, /@media\s*\(max-width:\s*600px\)/);
  assert.doesNotMatch(cleanCss, /@media\s*\(min-width/);
  const selectors = [...cleanCss.matchAll(/([^{}]+)\{/g)]
    .map(match => match[1].trim())
    .filter(selector => !selector.startsWith('@media'));
  assert.ok(selectors.length > 0);
  for (const selector of selectors) {
    assert.match(selector, /^body\.mobile-layout-101-active\s/, selector);
  }
});

test('main mobile WordCard uses natural content height and a balanced minimum frame', () => {
  assert.match(css, /#featuredWordCard[\s\S]*?height:\s*auto\s*!important/);
  assert.match(css, /min-height:\s*clamp\(248px,\s*66vw,\s*280px\)\s*!important/);
  assert.doesNotMatch(css, /#featuredWordCard[^{}]*height:\s*\d+px\s*!important/);
});

test('mobile SecondaryWordCardViewer cards use readable full-width natural sizing', () => {
  assert.match(css, /#wordHistoryList[\s\S]*?grid-template-columns:\s*minmax\(0,\s*1fr\)/);
  assert.match(css, /secondary-card-view[\\s\\S]*?>\\s*\\.word-card[\\s\\S]*?height:\\s*auto\\s*!important/);
  assert.match(css, /min-height:\s*172px\s*!important/);
  assert.doesNotMatch(css, /height:\s*230px\s*!important|height:\s*250px\s*!important/);
});

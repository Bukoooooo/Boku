const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8') + '\n' +
  fs.readFileSync(path.join(__dirname, '..', 'styles', 'responsive-feature-overrides.css'), 'utf8') + '\n' +
  fs.readFileSync(path.join(__dirname, '..', 'styles', 'mobile-navigation.css'), 'utf8') + '\n' +
  fs.readFileSync(path.join(__dirname, '..', 'styles', 'mobile-shell-presentation.css'), 'utf8') + '\n' +
  fs.readFileSync(path.join(__dirname, '..', 'styles', 'navigation.css'), 'utf8') + '\n' +
  fs.readFileSync(path.join(__dirname, '..', 'styles', 'browse-shared.css'), 'utf8');

test('mobile navigation uses the Browse header and three functional bottom destinations', () => {
  const navStart = html.indexOf('<nav id="mobileBottomNav"');
  const navEnd = html.indexOf('</nav>', navStart);
  assert.ok(navStart >= 0 && navEnd > navStart);
  const bottomNav = html.slice(navStart, navEnd);
  for (const id of ['tabWords', 'tabTopics', 'tabBrowse']) {
    assert.ok(bottomNav.includes('data-mobile-target="' + id + '"'), id + ' is reachable from the dock');
  }
  assert.equal((bottomNav.match(/data-mobile-target=/g) || []).length, 3);
  assert.match(html, /id="tabBuild"/);
  assert.match(html, /id="tabPartPractice"/);
  assert.match(html, /id="tabTransform"/);
  assert.match(html, /id="tabCheat"/);
  assert.match(html, /id="tabBrowse"/);
});

test('MobileLayOut101 centers its top tabs, removes Add Word from the bottom bar, and uses five destinations', () => {
  assert.match(html, /grid-template-columns:repeat\(4,max-content\)!important/, 'the four top tabs are centered as a fixed group');
  assert.ok(html.includes('#mobileBottomNav.mobile-bottom-nav{grid-template-columns:repeat(5,minmax(0,1fr))!important}'), 'the bottom bar has five equal destinations');
  assert.doesNotMatch(html, /<button[^>]*data-mobile-action="add"[^>]*>[^<]*<span class="nav-icon"[^>]*>⊕<\/span><span>Add Word<\/span><\/button>/, 'Add Word is removed from the bottom navigation');
});

test('Blue Graphite uses the Multiverse dark slate background and header with blue accents', () => {
  assert.match(html, /body\.blue-graphite\{[\s\S]*?background:linear-gradient\(135deg,#000000 0%,#0b1220 48%,#1E293B 100%\)!important/, 'Blue Graphite uses the Multiverse background gradient');
  assert.match(html, /body\.blue-graphite header\{[\s\S]*?background:linear-gradient\(105deg,rgba\(0,0,0,\.96\),rgba\(18,29,46,\.96\) 72%,rgba\(30,41,59,\.96\)\)!important/, 'Blue Graphite uses the Multiverse dark header gradient');
});

test('Browse uses a swipeable alphabet and compact two-column SecondaryWordCards on mobile', () => {
  const browse = fs.readFileSync(path.join(__dirname, '..', 'browse-topics.js'), 'utf8');
  const mobileBrowseCss = fs.readFileSync(path.join(__dirname, '..', 'styles', 'mobile-browse-familytree-fix.css'), 'utf8');
  assert.match(html, /#wordBrowsePanel \.browse-alphabet\{[^}]*flex-wrap:nowrap[^}]*overflow-x:auto/);
  assert.match(mobileBrowseCss, /grid-template-columns: repeat\(2, minmax\(0, 1fr\)\) !important/);
  assert.match(mobileBrowseCss, /grid-auto-rows: 120px/);
  assert.match(browse, /renderLetterNav\(base\)/);
  assert.match(browse, /activeLetter = button\.dataset\.letter/);
  assert.match(browse, /class="browse-word-entry /);
  assert.match(browse, /class="boku-shelf-card secondary-card-view"/);
});

test('mobile bottom navigation is visually icon-first with labels underneath, not button tiles', () => {
  assert.match(html, /#mobileBottomNav > button\[data-mobile-target\] \{[\s\S]*?flex-direction: column[\s\S]*?background: transparent !important/);
  assert.match(html, /#mobileBottomNav > button\[data-mobile-target\]\.active \{[\s\S]*?background: transparent !important/);
  assert.match(html, /#mobileBottomNav > button\[data-mobile-target\] \.nav-icon,[\s\S]*?background: transparent !important/);
  assert.match(html, /#mobileBottomNav > button\[data-mobile-target\] > span:last-child/);
  assert.equal((html.match(/<button[^>]*data-mobile-target=/g) || []).length, 3, 'all three destinations remain accessible and functional');
});

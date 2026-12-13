const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');

test('mobile navigation keeps four primary tabs at the top and remaining tools in the bottom bar', () => {
  const navStart = html.indexOf('<div class="navtabs header-nav">');
  const navEnd = html.indexOf('</div></div>', navStart);
  assert.ok(navStart >= 0 && navEnd > navStart, 'the header navigator exists');
  const nav = html.slice(navStart, navEnd);
  for (const id of ['tabWords', 'tabTopics', 'tabReading', 'tabBrowse']) {
    assert.ok(nav.includes('id="' + id + '"'), id + ' must remain in the top navigator');
  }
  for (const id of ['tabBuild', 'tabPartPractice', 'tabTransform', 'tabCheat']) {
    assert.ok(nav.includes('id="' + id + '"'), id + ' remains a real destination');
    assert.ok(html.includes('header .header-nav #' + id + ','), id + ' is included in the mobile top-row hide rule');
  }
  assert.match(html, /<nav id="mobileBottomNav" class="mobile-bottom-nav"/, 'the mobile bottom navigation exists');
  const bottomStart = html.indexOf('<nav id="mobileBottomNav"');
  const bottomEnd = html.indexOf('</nav>', bottomStart);
  const bottomNav = html.slice(bottomStart, bottomEnd);
  for (const id of ['tabBuild', 'tabPartPractice', 'tabTransform', 'tabCheat']) {
    assert.ok(html.includes('data-mobile-target="' + id + '"'), id + ' is reachable from the bottom bar');
  }
  assert.doesNotMatch(bottomNav, /data-mobile-action="add"/, 'Add Word is absent from the bottom bar');
  assert.match(html, /data-mobile-action="settings"/, 'Settings is accessible from the bottom bar');
  assert.match(html, /data-mobile-target="tabBuild" aria-label="Prefixes and Suffixes"/, 'the bottom destination uses its actual Prefixes and Suffixes name');
  assert.match(html, /header \.header-search-row\{\s*display:flex!important/, 'the mobile dictionary search row is restored');
  assert.match(html, /header \.header-word-search\{\s*display:block!important/, 'the dictionary search input is visible on mobile');
  assert.match(html, /header \.header-nav \.navtabs-main\{[^}]*flex-wrap:wrap!important[^}]*justify-content:center!important/, 'the mobile top navigation wraps and stays centered as a group');
  assert.match(html, /#layoutSidePanel,\.layout-side-panel\{display:none!important/, 'the mistaken Study Tools dock is removed');
  assert.match(html, /#mobileBottomNav\.mobile-bottom-nav\{\s*display:grid!important/, 'the bottom bar is visible on mobile');
  const bottomStart = html.indexOf('<nav id="mobileBottomNav"');
  const bottomEnd = html.indexOf('</nav>', bottomStart);
  const bottomNav = html.slice(bottomStart, bottomEnd);
  assert.doesNotMatch(bottomNav, /data-mobile-action="add"/, 'Add Word is not in the mobile bottom navigation');
  assert.match(html, /grid-template-columns:repeat\(5,minmax\(0,1fr\)\)!important/, 'the five remaining bottom items share the bar evenly');
  assert.match(html, /header \.header-nav\{\s*display:flex!important;align-items:center!important;justify-content:center!important/, 'the mobile navigation container itself is centered');
  assert.match(html, /header \.header-nav \.navtabs-main\{[\s\S]*?width:fit-content!important;max-width:100%!important;min-width:0!important;\s*margin:0 auto!important;gap:8px!important;overflow:visible!important/, 'the tab group has a centered intrinsic width');
  assert.match(html, /if\(button\.dataset\.mobileAction==='settings'\)/, 'Settings invokes the existing Settings control');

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

test('Browse alphabetical navigation is laid out as a tappable grid and has a compact word-only renderer', () => {
  const browse = fs.readFileSync(path.join(__dirname, '..', 'browse-topics.js'), 'utf8');
  assert.match(html, /\.browse-alphabet\{[\s\S]*?grid-template-columns:repeat\(7,minmax\(0,1fr\)\)!important/, 'the alphabet fits in a visible seven-column grid');
  assert.match(browse, /alphabetNav\.addEventListener\('click',[\s\S]*?activeLetter=button\.dataset\.letter/, 'tapping a letter changes the active Browse filter');
  assert.match(browse, /class="browse-word-tile" data-browse-word=/, 'Browse renders compact clickable word tiles');
  assert.match(browse, /root\.innerHTML=pageItems\.map\(w=>\{[\s\S]*?browse-word-tile/, 'the compact renderer replaces the full WordCard list');
});

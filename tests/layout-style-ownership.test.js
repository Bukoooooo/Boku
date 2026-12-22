const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const root = path.join(__dirname, '..');
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const mobileBrowseCss = fs.readFileSync(path.join(root, 'styles', 'mobile-browse.css'), 'utf8');
const serviceWorker = fs.readFileSync(path.join(root, 'sw.js'), 'utf8');

test('mobile Browse presentation is loaded from its own stylesheet', () => {
  assert.match(html, /<link rel="stylesheet" href="\.\/styles\/mobile-browse\.css">/);
  assert.doesNotMatch(html, /<style id="desktop-browse-layout-compatibility">/);
});

test('mobile Browse stylesheet is scoped only to the mobile shell', () => {
  const cleanCss = mobileBrowseCss.replace(/\/\*[\s\S]*?\*\//g, '');
  const selectors = [...cleanCss.matchAll(/([^{}]+)\{/g)]
    .map(match => match[1].trim())
    .filter(selector => !selector.startsWith('@media'));
  assert.ok(selectors.length > 0, 'mobile Browse selectors are present');
  for (const selector of selectors) {
    assert.match(selector, /^body\.mobile-layout-101-active\s/, selector);
    assert.doesNotMatch(selector, /body\.layout-hybrid|\.desktop-browse/, selector);
  }
});

test('desktop and mobile shell styles do not cross-own one another', () => {
  const desktopShell = fs.readFileSync(path.join(root, 'styles', 'desktop-shell-base.css'), 'utf8') +
    fs.readFileSync(path.join(root, 'styles', 'desktop-shell-proportions.css'), 'utf8');
  const mobileShell = [
    'mobile-shell.css',
    'mobile-shell-presentation.css',
    'mobile-navigation.css',
    'mobile-browse.css',
    'mobile-settings.css'
  ].map(name => fs.readFileSync(path.join(root, 'styles', name), 'utf8')).join('\n');
  assert.match(desktopShell, /body\.layout-hybrid/);
  assert.doesNotMatch(desktopShell, /mobile-layout-101-active/);
  assert.match(mobileShell, /body\.mobile-layout-101-active/);
  assert.doesNotMatch(mobileShell, /body\.layout-hybrid/);
});

test('shared Browse search and alphabet styles have their own stylesheet', () => {
  assert.ok(html.includes('<link rel="stylesheet" href="./styles/browse-shared.css">'));
  const browseCss = fs.readFileSync(path.join(root, 'styles', 'browse-shared.css'), 'utf8');
  assert.match(browseCss, /browse-alphabet/);
  assert.match(browseCss, /wordList/);
});

test('shared header navigation presentation has its own stylesheet', () => {
  assert.ok(html.includes('<link rel="stylesheet" href="./styles/navigation.css">'));
  const navigationCss = fs.readFileSync(path.join(root, 'styles', 'navigation.css'), 'utf8');
  assert.match(navigationCss, /header \.header-nav/);
});

test('mobile shell header and bottom navigation presentation has its own stylesheet', () => {
  assert.ok(html.includes('<link rel="stylesheet" href="./styles/mobile-shell-presentation.css">'));
  const shellCss = fs.readFileSync(path.join(root, 'styles', 'mobile-shell-presentation.css'), 'utf8');
  assert.match(shellCss, /mobile-bottom-nav/);
  assert.match(shellCss, /mobile-header-top/);
});

test('mobile Settings page presentation has its own stylesheet', () => {
  assert.ok(html.includes('<link rel="stylesheet" href="./styles/mobile-settings.css">'));
  const settingsCss = fs.readFileSync(path.join(root, 'styles', 'mobile-settings.css'), 'utf8');
  assert.match(settingsCss, /#mobileSettingsPage/);
  assert.match(settingsCss, /@media\(max-width:600px\)/);
});

test('universal WordCard and history presentation has its own stylesheet', () => {
  assert.ok(html.includes('<link rel="stylesheet" href="./styles/wordcard.css">'));
  const wordcardCss = fs.readFileSync(path.join(root, 'styles', 'wordcard.css'), 'utf8');
  assert.match(wordcardCss, /featuredWordCard|word-card|word-history/i);
});

test('Prefix and Suffix practice presentation has its own stylesheet', () => {
  assert.match(html, /<link rel="stylesheet" href="\.\/styles\/practice\.css">/);
  const practiceCss = fs.readFileSync(path.join(root, 'styles', 'practice.css'), 'utf8');
  assert.match(practiceCss, /practice-row|practice-entry|lesson-tools/);
});

test('Reading Library and collection presentation have feature-owned stylesheets', () => {
  for (const name of ['reading-library', 'collections', 'collection-study']) {
    assert.ok(html.includes('<link rel="stylesheet" href="./styles/' + name + '.css">'), name + ' stylesheet link exists');
  }
});

test('desktop Browse uses the restored controls with SecondaryWordCardViewer cards', () => {
  assert.ok(html.includes('id="wordBrowsePanel"'));
  assert.ok(html.includes('id="browseAlphabet"'));
  assert.ok(html.includes('id="wordPagination"'));
  const desktopBrowse = fs.readFileSync(path.join(root, 'desktop-browse.js'), 'utf8');
  assert.match(desktopBrowse, /\$\('wordList'\)/);
  assert.match(desktopBrowse, /class="boku-shelf-card secondary-card-view" data-secondary-card-view="true"/);
  assert.match(desktopBrowse, /const columns=width<=950\?3:4/);
  assert.match(desktopBrowse, /return columns\*8/);
  assert.match(desktopBrowse, /bridge\.renderCard\(item\)/);
  assert.doesNotMatch(desktopBrowse, /desktopBrowseExperience|desktopBrowseGrid/);
});

test('responsive feature overrides are extracted from the global style block', () => {
  assert.match(html, /<link rel="stylesheet" href="\.\/styles\/responsive-feature-overrides\.css">/);
  const responsiveOverrides = fs.readFileSync(path.join(root, 'styles', 'responsive-feature-overrides.css'), 'utf8');
  assert.ok(responsiveOverrides.includes('#wordBrowsePanel'));
  assert.ok(responsiveOverrides.includes('@media'));
});

test('mobile shell stylesheet is loaded independently', () => {
  assert.match(html, /<link rel="stylesheet" href="\.\/styles\/mobile-shell\.css">/);
  const mobileShellCss = fs.readFileSync(path.join(root, 'styles', 'mobile-shell.css'), 'utf8');
  assert.match(mobileShellCss, /#mobileAppShell/);
});

test('mobile navigation stylesheet is loaded independently', () => {
  assert.match(html, /<link rel="stylesheet" href="\.\/styles\/mobile-navigation\.css">/);
  const mobileNavigationCss = fs.readFileSync(path.join(root, 'styles', 'mobile-navigation.css'), 'utf8');
  assert.match(mobileNavigationCss, /body\.mobile-layout-101-active/);
});

test('mobile stylesheets are included in the offline app cache', () => {
  assert.match(serviceWorker, /boku-dictionary-v\d+/);
  assert.ok(serviceWorker.includes("'./Bokupng.png'"));
  assert.match(serviceWorker, /'\.\/styles\/mobile-browse\.css'/);
  assert.match(serviceWorker, /'\.\/styles\/mobile-navigation\.css'/);
  assert.match(serviceWorker, /'\.\/styles\/mobile-shell\.css'/);
  assert.match(serviceWorker, /'\.\/styles\/responsive-feature-overrides\.css'/);
  assert.match(serviceWorker, /'\.\/styles\/reading-library\.css'/);
  assert.match(serviceWorker, /'\.\/styles\/collections\.css'/);
  assert.match(serviceWorker, /'\.\/styles\/collection-study\.css'/);
  assert.match(serviceWorker, /'\.\/styles\/practice\.css'/);
  assert.match(serviceWorker, /'\.\/styles\/wordcard\.css'/);
  assert.match(serviceWorker, /'\.\/styles\/mobile-settings\.css'/);
  assert.match(serviceWorker, /'\.\/styles\/mobile-shell-presentation\.css'/);
  assert.match(serviceWorker, /'\.\/styles\/navigation\.css'/);
  assert.match(serviceWorker, /'\.\/styles\/browse-shared\.css'/);
  assert.match(serviceWorker, /'\.\/styles\/desktop-shell-base\.css'/);
  assert.match(serviceWorker, /'\.\/styles\/desktop-shell-proportions\.css'/);
  assert.match(serviceWorker, /'\.\/styles\/control-panel\.css'/);
});


test('theme presentation is extracted without changing its cascade position', () => {
  assert.ok(html.includes('<link rel="stylesheet" href="./styles/base.css">'), 'global base stylesheet is external');
  const baseCss = fs.readFileSync(path.join(root, 'styles', 'base.css'), 'utf8');
  assert.ok(baseCss.includes(':root{'), 'base stylesheet owns the root design tokens');
  assert.ok(baseCss.includes('body{'), 'base stylesheet owns the shared page foundation');
  assert.ok(serviceWorker.includes("'./styles/base.css'"), 'base stylesheet is included in offline assets');
  assert.match(html, /<link rel="stylesheet" href="\.\/styles\/themes\.css">/);
  const themesCss = fs.readFileSync(path.join(root, 'styles', 'themes.css'), 'utf8');
  for (const theme of ['midnight-purple', 'ocean-blue', 'portfolio-noir']) {
    assert.match(themesCss, new RegExp('body\\.' + theme));
  }
  assert.doesNotMatch(html, /Midnight Purple theme: a reversible visual skin/);
  assert.match(serviceWorker, /'\.\/styles\/themes\.css'/);
  assert.ok(html.includes('<link rel="stylesheet" href="./styles/themes-late.css">'));
  assert.ok(html.includes('<link rel="stylesheet" href="./styles/themes-blue-graphite.css">'));
  const lateThemes = fs.readFileSync(path.join(root, 'styles', 'themes-late.css'), 'utf8');
  const blueGraphiteTheme = fs.readFileSync(path.join(root, 'styles', 'themes-blue-graphite.css'), 'utf8');
  for (const theme of ['darkroom', 'multiverse', 'hyperspace-graphite']) {
    assert.ok(lateThemes.includes('body.' + theme), theme + ' theme is in its extracted stylesheet');
  }
  assert.ok(blueGraphiteTheme.includes('body.blue-graphite'), 'Blue Graphite theme is in its extracted stylesheet');
  assert.ok(serviceWorker.includes("'./styles/themes-late.css'"));
  assert.ok(serviceWorker.includes("'./styles/themes-blue-graphite.css'"));
  assert.ok(html.includes('<link rel="stylesheet" href="./styles/desktop-shell-refinements.css">'));
  assert.ok(html.includes('<link rel="stylesheet" href="./styles/desktop-header-refinements.css">'));
  const desktopShellRefinements = fs.readFileSync(path.join(root, 'styles', 'desktop-shell-refinements.css'), 'utf8');
  const desktopHeaderRefinements = fs.readFileSync(path.join(root, 'styles', 'desktop-header-refinements.css'), 'utf8');
  assert.ok(desktopShellRefinements.includes('body.layout-hybrid'));
  assert.ok(desktopHeaderRefinements.includes('body.layout-hybrid'));
  assert.ok(serviceWorker.includes("'./styles/desktop-shell-refinements.css'"));
  assert.ok(serviceWorker.includes("'./styles/desktop-header-refinements.css'"));
  const ownedStyles = {
    dashboard: ['dashboard.css', '#cryptoDashboardRail'],
    audio: ['audio-controls.css', '.word-listen'],
    wordcard: ['wordcard-controls.css', '.word-icon-button'],
    mobileShell: ['mobile-shell-refinements.css', '.header-search-row'],
    mobileBrowse: ['mobile-browse-refinements.css', 'body.mobile-layout-101-active.mobile-browse-active'],
    browse: ['browse-refinements.css', '#wordBrowsePanel .browse-heading'],
    wordBuilding: ['word-building.css', '.morph-grid'],
    responsiveFoundation: ['responsive-foundation.css', 'env(safe-area-inset-bottom)'],
    wordcardMeta: ['wordcard-meta.css', '.word-meta'],
    navigationRefinements: ['navigation-refinements.css', '#addToggle'],
    mobileNavigation: ['mobile-navigation.css', 'overflow-wrap:normal!important'],
    mobileBrowseBase: ['mobile-browse.css', 'overflow-wrap:anywhere!important']
  };
  for (const [name, [file, selector]] of Object.entries(ownedStyles)) {
    const css = fs.readFileSync(path.join(root, 'styles', file), 'utf8');
    assert.ok(css.includes(selector), name + ' rules live in their feature-owned stylesheet');
    if (name === 'mobileShell') {
      assert.ok(css.includes('body.mobile-layout-101-active #mobileAppShell>header'), 'mobile header refinements target the actual mobile shell');
      assert.ok(!css.includes('body.layout-hybrid'), 'mobile shell refinements do not depend on the desktop shell class');
    }
    assert.ok(html.includes('./styles/' + file), name + ' stylesheet is linked');
    assert.ok(serviceWorker.includes("'./styles/" + file + "'"), name + ' stylesheet is precached');
  }
});



test('SecondaryCardView styling is linked and cached for offline use', () => {
  assert.ok(html.includes('<link rel="stylesheet" href="./styles/secondary-card-view.css">'));
  const secondaryCss = fs.readFileSync(path.join(root, 'styles', 'secondary-card-view.css'), 'utf8');
  assert.match(secondaryCss, /aspect-ratio:\s*1\s*\/\s*1/);
  assert.match(secondaryCss, /SecondaryWordCardViewer: content-sized cards/);
  assert.match(secondaryCss, /height:100%!important/);
  assert.match(secondaryCss, /-webkit-line-clamp:3/);
  assert.match(secondaryCss, /#morphGrid/);
  assert.match(secondaryCss, /#practiceCategoryGrid/);
  assert.match(secondaryCss, /\.answer-row,[\s\S]*?display:none!important/);
  assert.match(secondaryCss, /\.word-history-list\{[^}]*repeat\(4,minmax\(0,1fr\)\)/);
  assert.match(secondaryCss, /#wordList\.browse-word-grid\{[^}]*repeat\(4,minmax\(0,1fr\)\)/);
  assert.match(secondaryCss, /body\.layout-hybrid #wordBrowsePanel #wordList\.browse-word-grid\{[^}]*repeat\(4,minmax\(0,1fr\)\)/);
  assert.match(secondaryCss, /\.collection-grid\{[^}]*repeat\(4,minmax\(0,1fr\)\)/);
  assert.match(secondaryCss, /body\.layout-hybrid \.boku-shelf-card\.secondary-card-view>\.word-card\{[^}]*aspect-ratio:1\/1/);
  const practiceCss = fs.readFileSync(path.join(root, 'styles', 'home-practice-refinements.css'), 'utf8');
  assert.match(practiceCss, /#practiceWordList\.practice-list\{[^}]*repeat\(4,minmax\(0,1fr\)\)/);
  assert.match(practiceCss, /\.boku-word-shelf-grid\{grid-template-columns:repeat\(4,minmax\(0,1fr\)\)/);
  const browseSharedCss = fs.readFileSync(path.join(root, 'styles', 'browse-shared.css'), 'utf8');
  assert.match(browseSharedCss, /#wordList\.browse-word-grid\{grid-template-columns:repeat\(4,minmax\(0,1fr\)\)/);
  const marketHome = fs.readFileSync(path.join(root, 'boku-market-home.js'), 'utf8');
  assert.match(marketHome, /boku-shelf-card secondary-card-view/);
  assert.match(html, /visibleEntries\.map\(renderSecondaryCardView\)/);
  assert.match(html, /data-secondary-card-view="true"/);
  assert.match(html, /\[data-market-target\],\[data-boku-target\]/);
  assert.ok(serviceWorker.includes("'./styles/secondary-card-view.css'"));
  assert.match(serviceWorker, /boku-dictionary-v\d+/);
});

test('every linked stylesheet exists and is included in the offline cache', () => {
  const tags = [...html.matchAll(/<link\b[^>]*>/gi)].map(match => match[0]);
  const stylesheets = tags
    .filter(tag => /\brel=["']stylesheet["']/i.test(tag))
    .map(tag => {
      const href = tag.match(/\bhref=["']([^"']+)["']/i);
      return href && href[1];
    })
    .filter(Boolean);
  const appFilesStart = serviceWorker.indexOf('const APP_FILES = [');
  const appFilesEnd = serviceWorker.indexOf('];', appFilesStart);
  assert.ok(stylesheets.length > 0, 'the document declares its stylesheets');
  const embeddedStyleIds = [...html.matchAll(/<style\b[^>]*\bid=["']([^"']+)["'][^>]*>/gi)].map(match => match[1]);
  assert.deepEqual(embeddedStyleIds, ['boku-wordcard-only-home-style', 'boku-search-settings-refinement'], 'only the two scoped, feature-owned inline overrides remain');
  const cached = new Set([...serviceWorker.slice(appFilesStart, appFilesEnd).matchAll(/'([^']+)'/g)].map(match => match[1]));
  const missing = stylesheets.filter(href => {
    const localPath = href.startsWith('./') ? href.slice(2) : href;
    return !fs.existsSync(path.join(root, localPath)) || !cached.has(href);
  });
  assert.deepEqual(missing, [], 'every linked stylesheet exists and is precached for offline use');
});

test('hero WordCard is home-only and compact home/practice refinements are loaded offline', () => {
  assert.match(html, /<link rel="stylesheet" href="\.\/styles\/home-practice-refinements\.css">/);
  assert.ok(html.includes('<script src="./boku-hero-wordcard.js"></script>'));
  const heroScript = fs.readFileSync(path.join(root, 'boku-hero-wordcard.js'), 'utf8');
  const refinementCss = fs.readFileSync(path.join(root, 'styles', 'home-practice-refinements.css'), 'utf8');
  assert.match(heroScript, /boku-home-view/);
  assert.match(heroScript, /boku:word-home/);
  assert.match(refinementCss, /#practiceWordList\.practice-list\{[^}]*repeat\(4,minmax\(0,1fr\)\)/);
  assert.match(refinementCss, /\.boku-shelf-card \.word\{font-size:14px/);
  assert.ok(serviceWorker.includes("'./boku-hero-wordcard.js'"));
  assert.ok(serviceWorker.includes("'./styles/home-practice-refinements.css'"));
});


test('Viewing History SecondaryWordCardViewers have a fixed equal-height frame', () => {
  const secondaryCss = fs.readFileSync(path.join(root, 'styles', 'secondary-card-view.css'), 'utf8');
  assert.match(secondaryCss, /#wordHistoryList\s*\{[^}]*grid-auto-rows:250px!important/);
  assert.match(secondaryCss, /#wordHistoryList>\.secondary-card-view\s*\{[^}]*height:250px!important/);
  assert.match(secondaryCss, /#wordHistoryList>\.secondary-card-view>\.word-card\s*\{[^}]*max-height:250px!important/);
  assert.match(secondaryCss, /@media\(max-width:600px\)[\s\S]*#wordHistoryList[\s\S]*grid-auto-rows:230px!important/);
  assert.match(serviceWorker, /boku-dictionary-v\d+/);
});


test('Desktop Browse keeps SecondaryWordCardViewer cards while mobile Browse uses a compact list', () => {
  const desktopBrowse = fs.readFileSync(path.join(root, 'desktop-browse.js'), 'utf8');
  const mobileBrowse = fs.readFileSync(path.join(root, 'browse-topics.js'), 'utf8');
  const secondaryCss = fs.readFileSync(path.join(root, 'styles', 'secondary-card-view.css'), 'utf8');
  const mobileCss = fs.readFileSync(path.join(root, 'styles', 'mobile-browse.css'), 'utf8');
  assert.match(desktopBrowse, /return columns\*8/);
  assert.match(desktopBrowse, /class="boku-shelf-card secondary-card-view"/);
  assert.match(mobileBrowse, /const pageSize\s*=\s*16/);
  assert.match(mobileBrowse, /class="browse-word-tile" data-open-word=/);
  assert.doesNotMatch(mobileBrowse, /BokuBrowseBridge\.renderCard\(word\)/);
  assert.match(mobileCss, /grid-template-columns:repeat\(3,minmax\(0,1fr\)\)!important/);
  assert.match(secondaryCss, /body\.layout-hybrid \.boku-shelf-card\.secondary-card-view>\.word-card/);
  assert.match(secondaryCss, /#wordBrowsePanel #wordList\.browse-word-grid\s*\{[^}]*grid-auto-rows:250px!important/);
});


test('Home WordCard audio uses browser speech synthesis with an available English voice', () => {
  assert.match(html, /function speak\(word\)/);
  assert.match(html, /engine\.getVoices\(\)/);
  assert.match(html, /engine\.resume\(\)/);
  assert.match(html, /engine\.speak\(utterance\)/);
});

test('Home carousel does not draw a yellow outline around the whole WordCard area on button focus', () => {
  const storefrontCss = fs.readFileSync(path.join(root, 'styles', 'lootbar-full-rebuild.css'), 'utf8');
  assert.doesNotMatch(storefrontCss, /\.boku-hero-carousel:focus-within\s*\{\s*outline:\s*2px solid var\(--boku-gold\)/);
});


test('WordCard sound buttons pass the spelling directly to speech playback', () => {
  const renderer = fs.readFileSync(path.join(root, 'word-card.js'), 'utf8');
  assert.match(renderer, /data-audio="[^"]*esc\(spelling\)/);
  assert.match(html, /target\.hasAttribute\('data-audio'\)[\s\S]*?speak\(target\.dataset\.audio\)/);
});


test('Home Main WordCard binds its speaker directly to the active word', () => {
  const homeRenderer = fs.readFileSync(path.join(root, 'boku-hero-wordcard.js'), 'utf8');
  assert.match(homeRenderer, /layer\.querySelector\('\.word-listen\[data-audio\]'\)/);
  assert.match(homeRenderer, /window\.speak\(word\.word\)/);
});


test('Home Main WordCard audio prevents the delegated handler from firing twice', () => {
  const homeRenderer = fs.readFileSync(path.join(root, 'boku-hero-wordcard.js'), 'utf8');
  assert.match(homeRenderer, /homeSpeaker\.addEventListener\('click',[\s\S]*?event\.stopImmediatePropagation\(\)/);
});

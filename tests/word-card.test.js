const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const test = require('node:test');

const root = path.resolve(__dirname, '..');
const source = fs.readFileSync(path.join(root, 'word-card.js'), 'utf8');
const context = { window: {} };
vm.runInNewContext(source, context, { filename: 'word-card.js' });
const WordCard = context.window.BokuWordCard;

test('adapts legacy words into the canonical WordCard model', () => {
  const record = WordCard.createRecord('beautiful', {
    pos: ['adjective'],
    syllables: 3
  }, {
    id: 'v1',
    word: 'beautiful',
    group: 1,
    definition: 'Pleasing to the senses or mind.',
    chunks: ['Bea', 'Uti', 'Ful'],
    familyGroupIds: ['family-beauty']
  });

  assert.equal(record.schemaVersion, 1);
  assert.equal(record.id, 'v1');
  assert.equal(record.canonicalId, 'word:beautiful');
  assert.equal(record.displaySpelling, 'Beautiful');
  assert.deepEqual(Array.from(record.grammar.partsOfSpeech), ['adjective']);
  assert.equal(record.syllables.count, 3);
  assert.equal(record.syllables.division, null);
  assert.deepEqual(Array.from(record.visualChunks.items), ['Bea', 'Uti', 'Ful']);
  assert.equal(record.meanings[0].definition, 'Pleasing to the senses or mind.');
  assert.deepEqual(Array.from(record.relationships.familyGroupIds), ['family-beauty']);
});


test('falls back to the spelling when a legacy record has an empty visual-chunks array', () => {
  const record = WordCard.createRecord('different', {}, {
    id: 'empty-chunks', word: 'different', chunks: []
  });
  assert.deepEqual(Array.from(record.visualChunks.items), ['different']);
  assert.match(WordCard.render(record), /<div class="chunks">different<\/div>/);
});

test('shows an outlined favorite star and a yellow filled star when saved', () => {
  const record = WordCard.createRecord('favorite', {}, {
    id: 'favorite-star', word: 'favorite', chunks: ['Fa', 'Vor', 'Ite']
  });
  const inactiveHtml = WordCard.render(record);
  assert.match(inactiveHtml, /class="star word-icon-button " [^>]*>☆<\/button>/);
  record.learning.favorite = true;
  const activeHtml = WordCard.render(record);
  assert.match(activeHtml, /class="star word-icon-button on" [^>]*>★<\/button>/);
});

test('does not repeat the group label inside the WordCard body', () => {
  const record = WordCard.createRecord('beautiful', {}, { id: 'group-label', word: 'beautiful', group: 1, chunks: ['Bea', 'Uti', 'Ful'] });
  const html = WordCard.render(record);
  assert.doesNotMatch(html, /<span class="tag">Group 1<\/span>/);
});

test('keeps visual chunks separate from authentic syllable data', () => {
  const record = WordCard.createRecord('example', { syllables: 3 }, {
    id: 'v2', word: 'example', chunks: ['Ex', 'Am', 'Ple']
  });

  assert.deepEqual(Array.from(record.visualChunks.items), ['Ex', 'Am', 'Ple']);
  assert.equal(record.syllables.count, 3);
  assert.equal(record.syllables.division, null);
});

test('shows the P/S control on words without morphology data but does not invent highlights', () => {
  const record = WordCard.createRecord('example', {}, {
    id: 'v3', word: 'example', chunks: ['Ex', 'Am', 'Ple']
  });

  const html = WordCard.render(record, { showParts: true });
  assert.equal(html.includes('word-part-prefix'), false);
  assert.equal(html.includes('word-part-suffix'), false);
  assert.match(html, /data-parts-toggle="v3"/);
});

test('renders likely morphology candidates separately from verified segments', () => {
  const record = WordCard.createRecord('happiness', {
    morphology: {
      likelySegments: [{
        type: 'suffix', text: 'ness', start: 5, end: 9,
        verification: 'likely', source: 'affix-pattern'
      }]
    }
  }, {
    id: 'v3-likely', word: 'happiness', chunks: ['Hap', 'Pi', 'Ness']
  });

  const html = WordCard.render(record, { showParts: true });
  assert.match(html, /word-part-suffix/);
  assert.match(html, /Likely suffix: ness/);
  assert.equal(WordCard.verifiedSegments(record).length, 0);
  assert.equal(WordCard.likelySegments(record).length, 1);
});

test('highlights only explicitly verified morphology when enabled', () => {
  const record = WordCard.createRecord('beautiful', {
    morphology: {
      verification: 'verified',
      segments: [{
        type: 'suffix', text: 'ful', start: 6, end: 9, verification: 'verified'
      }]
    }
  }, {
    id: 'v4', word: 'beautiful', chunks: ['Bea', 'Uti', 'Ful']
  });

  const enabled = WordCard.render(record, { showParts: true });
  const disabled = WordCard.render(record, { showParts: false });
  assert.match(enabled, /word-part-suffix/);
  assert.ok(enabled.includes('role="button"'));
  assert.equal(disabled.includes('word-part-suffix'), false);
});

test('renders incomplete family members as explicit pending WordCards', () => {
  const record = WordCard.createRecord('beautification', {}, {
    id: 'pending-family-beautification',
    word: 'beautification',
    chunks: ['beautification'],
    pendingFamily: true
  });
  const html = WordCard.render(record);
  assert.doesNotMatch(html, /Family word · details pending/);
  assert.match(html, /has not been added or verified yet/);
  assert.match(html, /chunk-edit word-icon-button[^>]*disabled/);
});

test('renders the family tree collapsed by default with an accessible show and hide toggle', () => {
  const record = WordCard.createRecord('beautiful', {}, {
    id: 'family-toggle', word: 'beautiful', chunks: ['Bea', 'Uti', 'Ful']
  });
  const html = WordCard.render(record, {
    familyHtml: '<div class="word-family"><button class="family-link">Beautifully</button></div>'
  });
  assert.match(html, /<details class="family-tree-toggle">/);
  assert.doesNotMatch(html, /<details class="family-tree-toggle"[^>]*open/);
  assert.match(html, /Show family tree/);
  assert.match(html, /Hide family tree/);
  assert.match(html, /data-family-word|family-link/);
});

test('supports multiple meanings without requiring them for legacy words', () => {
  const record = WordCard.createRecord('light', {}, {
    id: 'v5',
    word: 'light',
    meanings: [
      { definition: 'The natural agent that makes things visible.' },
      { definition: 'Not heavy.' }
    ]
  });

  const html = WordCard.render(record);
  assert.match(html, /natural agent/);
  assert.match(html, /Not heavy/);
});

test('shows 14 Light meanings without generated examples or an extra legacy-definition label', () => {
  const record = WordCard.createRecord('light', {}, {
    id: 'light-direct', word: 'light',
    definition: 'of comparatively little physical weight or density',
    chunks: ['Light']
  });
  assert.equal(record.meanings.length, 14);
  assert.deepEqual(
    Array.from(new Set(record.meanings.map(meaning => meaning.partOfSpeech))),
    ['noun', 'verb', 'adjective', 'adverb']
  );
  assert.equal(record.legacyDefinition, 'of comparatively little physical weight or density');
  assert.ok(record.meanings.every(meaning => meaning.examples.length === 0));
  assert.equal(record.meanings.some(meaning => /start burning|set something on fire/i.test(meaning.definition)), false);
  const html = WordCard.render(record);
  assert.doesNotMatch(html, /Original Boku definition/);
  assert.doesNotMatch(html, /of comparatively little physical weight or density/);
  assert.doesNotMatch(html, /The morning light filled the room/);
  assert.doesNotMatch(html, /For the short trip, we decided to travel light/);
  assert.match(html, /data-pos-select="noun"/);
  assert.match(html, /data-pos-select="verb"/);
  assert.match(html, /data-pos-select="adjective"/);
  assert.match(html, /data-pos-select="adverb"/);
  assert.equal((html.match(/class="word-meaning"/g) || []).length, 14);
});

test('escapes word and definition content before rendering', () => {
  const record = WordCard.createRecord('<script>', {}, {
    id: 'v6', word: '<script>', definition: '<img src=x onerror=alert(1)>',
    chunks: ['<script>']
  });

  const html = WordCard.render(record);
  assert.equal(html.includes('<script>'), false);
  assert.match(html, /&lt;script&gt;/);
  assert.match(html, /&lt;img/);
});

test('provides a permanent selected-word display and routes family clicks to it', () => {
  const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8') + '\n' +
    fs.readFileSync(path.join(root, 'styles', 'collection-study.css'), 'utf8') + '\n' +
    fs.readFileSync(path.join(root, 'styles', 'navigation.css'), 'utf8');
  assert.match(html, /id="featuredWordCard"/);
  assert.match(html, /function renderSelectedWord\(/);
  assert.match(html, /function openFamilyWord\(target,fromBrowseList\)/);
  assert.match(html, /renderSelectedWord\(\);/);
  assert.match(html, /openFamilyWord\(target\.dataset\.familyWord,container\.id==='wordList'\)/);
  assert.doesNotMatch(html, /card\?\.scrollIntoView\(\{behavior:'smooth',block:'center'\}\)/);
  assert.match(html, /data-family-word=/);
  assert.ok(html.includes('let selectedPendingWord=saved.selectedPendingWord?{'));
  assert.match(html, /selectedPendingWord:selectedPendingWord\?\.word\|\|null/);
});

test('all inline scripts in index.html remain syntactically valid', () => {
  const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8') + '\n' +
    fs.readFileSync(path.join(root, 'styles', 'collection-study.css'), 'utf8') + '\n' +
    fs.readFileSync(path.join(root, 'styles', 'navigation.css'), 'utf8');
  const scripts = Array.from(html.matchAll(/<script([^>]*)>([\s\S]*?)<\/script>/gi));
  assert.ok(scripts.length >= 2, 'expected application and service-worker scripts');
  for (const match of scripts) {
    if (/\bsrc\s*=/.test(match[1])) continue;
    assert.doesNotThrow(() => new Function(match[2]), 'inline script should parse');
  }
});

test('renders visible part of speech and the original no-waves speaker icon', () => {
  const record = WordCard.createRecord('beautiful', { pos: ['adjective'] }, {
    id: 'v7', word: 'beautiful', chunks: ['Bea', 'Uti', 'Ful']
  });
  const html = WordCard.render(record);
  assert.match(html, /aria-label="Part of speech">Adjective/);
  assert.match(html, /data-audio="Beautiful"/);
  assert.doesNotMatch(html, /<path d="M15\.5 8\.5/);
  assert.match(html, /class="word-listen word-icon-button"/);
  assert.equal(html.includes('>i</span>'), false, 'the old information icon should not be rendered');
});

test('highlights only source-backed morphology records from the metadata dataset', () => {
  const metadata = JSON.parse(fs.readFileSync(path.join(root, 'word-metadata.json'), 'utf8'));
  const beautiful = WordCard.createRecord('beautiful', metadata.beautiful, {
    id: 'v8', word: 'beautiful', chunks: ['Bea', 'Uti', 'Ful']
  });
  const beautifully = WordCard.createRecord('beautifully', metadata.beautifully, {
    id: 'v9', word: 'beautifully', chunks: ['Beau', 'Ti', 'Ful', 'Ly']
  });
  assert.match(WordCard.render(beautiful, { showParts: true }), /word-part-suffix/);
  const adverbHtml = WordCard.render(beautifully, { showParts: true });
  assert.equal((adverbHtml.match(/word-part-suffix/g) || []).length, 2);
});

test('normalizes family data from either a groups object or a direct array', () => {
  const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8') + '\n' +
    fs.readFileSync(path.join(root, 'styles', 'collection-study.css'), 'utf8') + '\n' +
    fs.readFileSync(path.join(root, 'styles', 'navigation.css'), 'utf8');
  assert.match(html, /Array\.isArray\(data\)\?data:/);
  assert.match(html, /Array\.isArray\(source\?\.members\)/);
  assert.match(html, /familyIds=\[\.\.\.wordFamilyGroups\.values\(\)\]/);
});
test('global morphology setting clears stale per-word overrides', () => {
  const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8') + '\n' +
    fs.readFileSync(path.join(root, 'styles', 'collection-study.css'), 'utf8') + '\n' +
    fs.readFileSync(path.join(root, 'styles', 'navigation.css'), 'utf8');
  assert.match(html, /Object\.keys\(partOverrides\)\.forEach\(id=>delete partOverrides\[id\]\)/);
  assert.match(html, /getWordMetadata\(word\.word\)/);
});
test('places Add Word after the rules tab at the far right of the header navigation', () => {
  const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8') + '\n' +
    fs.readFileSync(path.join(root, 'styles', 'collection-study.css'), 'utf8') + '\n' +
    fs.readFileSync(path.join(root, 'styles', 'navigation.css'), 'utf8');
  assert.match(html, /id="tabCheat"[^>]*>Spelling Rules and Explanations<\/button><button id="addToggle"/);
  assert.match(html, /header \.header-nav #addToggle\{margin-left:auto\}/);
});

test('migrates legacy favorite IDs to stable case-insensitive word keys', () => {
  const words = [{ id: 's0', word: 'Beautiful' }, { id: 'c0', word: 'MyWord' }];
  const favorites = WordCard.migrateFavorites(['s0', 'myword', 'unknown'], words);
  assert.deepEqual(Array.from(favorites).sort(), ['beautiful', 'myword', 'unknown']);
});
test('favorite toggling uses a stable word key and can be reversed', () => {
  const favorites = new Set();
  assert.equal(WordCard.toggleFavorite(favorites, 'Beautiful'), true);
  assert.equal(favorites.has('beautiful'), true);
  assert.equal(WordCard.toggleFavorite(favorites, 'BEAUTIFUL'), false);
  assert.equal(favorites.size, 0);
});
test('favorite button exposes its current state accessibly', () => {
  const record = WordCard.createRecord('beautiful', {}, { id: 's0', word: 'beautiful', favorite: true });
  const html = WordCard.render(record);
  assert.match(html, /aria-pressed="true"/);
  assert.match(html, /Remove from favorites/);
});
test('WordCard actions use delegated listeners and check answers inside the clicked card', () => {
  const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8') + '\n' +
    fs.readFileSync(path.join(root, 'styles', 'collection-study.css'), 'utf8') + '\n' +
    fs.readFileSync(path.join(root, 'styles', 'navigation.css'), 'utf8');
  assert.match(html, /container\.addEventListener\('click'/);
  assert.match(html, /check\(target\.dataset\.check,target\.closest\('\.word-card'\)\)/);
  assert.match(html, /check\(answer\.dataset\.answer,answer\.closest\('\.word-card'\)\)/);
  assert.match(html, /container\.dataset\.wordCardActionsBound==='true'/);
  assert.match(html, /favorites\.has\(BokuWordCard\.favoriteKey\(w\.word\)\)/);
});

test('migrates favourites safely when the word array contains sparse slots', () => {
  const words = [];
  words[0] = { id: 's0', word: 'starter' };
  words[2] = { id: 'v2', word: 'just' };
  const favorites = WordCard.migrateFavorites(['v2'], words);
  assert.deepEqual(Array.from(favorites), ['just']);
});

test('WordCard offers a direct action to add a word to a custom collection', () => {
  const record = WordCard.createRecord('beautiful', {}, { id: 'collection-test', word: 'beautiful' });
  const html = WordCard.render(record);
  assert.match(html, /data-collection-add="beautiful"/);
  assert.match(html, /Add to a study collection/);
  assert.match(html, /class="collection-add word-icon-button"/);
});
test('custom collections are persisted and selectable from Browse', () => {
  const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8') + '\n' +
    fs.readFileSync(path.join(root, 'styles', 'collection-study.css'), 'utf8') + '\n' +
    fs.readFileSync(path.join(root, 'styles', 'navigation.css'), 'utf8');
  const browse = fs.readFileSync(path.join(root, 'desktop-browse.js'), 'utf8');
  assert.match(html, /customCollections/);
  assert.match(html, /function openCollectionPicker\(/);
  assert.match(html, /function showCollections\(/);
});

test('custom collections open in a dedicated full-page WordCard-only study view', () => {
  const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8') + '\n' +
    fs.readFileSync(path.join(root, 'styles', 'collection-study.css'), 'utf8') + '\n' +
    fs.readFileSync(path.join(root, 'styles', 'navigation.css'), 'utf8');
  assert.match(html, /id="collectionStudyPage"/);
  assert.match(html, /id="collectionStudyCards"/);
  assert.match(html, /window\.openCollectionStudyPage=function\(id\)/);
  assert.match(html, /onclick="window\.openCollectionStudyPage\(this\.dataset\.openCollection\)"/);
  assert.match(html, /function closeCollectionStudyPage\(/);
  assert.match(html, /collection-study-page\{position:fixed;inset:0/);
  assert.match(html, /data-collection-remove=/);
  assert.doesNotMatch(html, /id="collectionDetailWords"/);
});

test('collection page becomes visible before WordCard rendering begins', () => {
  const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8') + '\n' +
    fs.readFileSync(path.join(root, 'styles', 'collection-study.css'), 'utf8') + '\n' +
    fs.readFileSync(path.join(root, 'styles', 'navigation.css'), 'utf8');
  const start = html.indexOf('window.openCollectionStudyPage=function(id)');
  const visible = html.indexOf("$('collectionStudyPage').classList.remove('hidden')", start);
  const render = html.indexOf('collectionWordRecords(c)', start);
  assert.ok(start >= 0 && visible > start && render > visible);
  assert.match(html, /collection-study-error/);
  assert.match(html, /wordError\.message/);
});


test('secondary WordCard definition previews end with three dots and preserve the full definition', () => {
  const full = 'A deliberately long definition that should be shortened in compact secondary WordCards while remaining complete in the active WordCard view.';
  const record = WordCard.createRecord('example', {}, { id: 'preview-test', word: 'example', definition: full });
  const secondary = WordCard.render(record, { definitionPreviewLimit: 58 });
  const complete = WordCard.render(record);
  assert.match(secondary, /data-definition-truncated="true"/);
  assert.ok(secondary.includes('...'));
  assert.ok(secondary.includes('title="' + full + '"'));
  assert.ok(complete.includes(full));
  assert.doesNotMatch(complete, /data-definition-truncated="true"/);
});


test('renders separate POS meaning groups with only the first group visible', () => {
  const pos = ['adjective', 'adverb', 'noun', 'verb'];
  const meanings = pos.map((partOfSpeech) => ({
    id: 'light-' + partOfSpeech,
    partOfSpeech,
    definition: partOfSpeech + ' meaning'
  }));
  const record = WordCard.createRecord('light', {}, {
    id: 'light-pos-test',
    word: 'light',
    definition: 'of comparatively little physical weight or density',
    meanings
  });
  const html = WordCard.render(record);
  assert.equal((html.match(/data-pos-select=/g) || []).length, 4);
  assert.equal((html.match(/data-pos-group=/g) || []).length, 4);
  const activeGroup = html.match(/<section[^>]*data-pos-group="adjective"[^>]*>/);
  assert.ok(activeGroup, 'expected an adjective meaning group');
  assert.match(activeGroup[0], /class="word-meaning-group is-selected"/);
  for (const partOfSpeech of pos.slice(1)) {
    const group = html.match(new RegExp('<section[^>]*data-pos-group="' + partOfSpeech + '"[^>]*>'));
    assert.ok(group, 'expected a ' + partOfSpeech + ' meaning group');
    assert.match(group[0], /\shidden(?:\s|>)/, partOfSpeech + ' group should start hidden');
  }
  assert.match(html, /data-pos-select="adverb"/);
  assert.equal(record.legacyDefinition, 'of comparatively little physical weight or density');
  assert.doesNotMatch(html, /of comparatively little physical weight or density/);
});

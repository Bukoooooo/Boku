const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

let clickHandler = null;
global.window = global;
global.document = {
  createElement() { return { textContent: '' }; },
  head: { appendChild() {} },
  addEventListener(type, handler) {
    if (type === 'click') clickHandler = handler;
  }
};

vm.runInThisContext(fs.readFileSync('word-card.js', 'utf8'), { filename: 'word-card.js' });
vm.runInThisContext(
  fs.readFileSync('research/vocabulary-enrichment/light-test-data.js', 'utf8'),
  { filename: 'light-test-data.js' }
);

const fixture = global.BokuLightEnrichment;
assert.equal(fixture.meanings.length, 15, 'fixture must contain exactly 15 review-required meanings');
assert.equal(fixture.status, 'test-only-review-required');
assert.deepEqual(
  fixture.partsOfSpeech.slice().sort(),
  ['adjective', 'adverb', 'noun', 'verb'].sort()
);

const originalDefinition = 'of comparatively little physical weight or density';
const record = BokuWordCard.createRecord('light', {}, {
  word: 'light',
  definition: originalDefinition,
  meanings: fixture.meanings,
  pos: fixture.partsOfSpeech
});
const html = BokuWordCard.render(record);

assert.equal((html.match(/data-meaning-id=/g) || []).length, 15, 'all 15 meanings must render');
assert.equal((html.match(/data-pos-select=/g) || []).length, 4, 'all four POS controls must render');
assert.equal((html.match(/<article class="word-card"/g) || []).length, 1, 'render exactly one WordCard');
assert.equal(record.legacyDefinition, originalDefinition, 'preserve the exact original Boku definition in the record');
assert.ok(html.includes(originalDefinition), 'show the original definition as one of the adjective meanings');
assert.ok(!html.includes('Original Boku definition (preserved)'));
assert.ok(fixture.meanings.slice(0, 14).every(meaning => meaning.examples.length === 0), 'existing meanings remain without generated examples');
assert.equal(fixture.meanings[6].definition, 'To become illuminated, especially when a lamp or other device is switched on.', 'the intransitive illumination sense uses the narrower Collins-supported definition');
assert.equal(fixture.meanings[6].verification, 'review-required', 'the dictionary-backed sense remains a candidate pending full review');
assert.equal(fixture.meanings[14].examples.length, 2, 'the new fire-starting sense has two researched examples');
assert.match(fixture.meanings[14].definition, /start a fire or cause something to begin burning/i);
assert.ok(!/data-meaning-id="[^"]+"[^>]*\shidden/.test(html), 'individual meanings must not be hidden by POS');
assert.ok(!/data-meaning-pos="[^"]+"[^>]*\shidden/.test(html), 'individual meanings must remain accessible within their group');

const expectedCounts = { adjective: 6, adverb: 1, noun: 5, verb: 3 };
for (const [pos, count] of Object.entries(expectedCounts)) {
  const group = html.match(new RegExp('<section[^>]*data-pos-group="' + pos + '"[^>]*>([\\s\\S]*?)</section>'));
  assert.ok(group, 'missing ' + pos + ' group');
  assert.equal((group[1].match(/data-meaning-id=/g) || []).length, count, pos + ' meaning count mismatch');
  assert.equal(/\shidden(?:\s|>)/.test(group[0]), false, pos + ' group should be visible initially');
}

assert.ok(clickHandler, 'POS click handler must be registered');
const positions = ['adjective', 'adverb', 'noun', 'verb'];
const buttons = positions.map(pos => ({
  pos,
  attributes: { 'data-pos-select': pos, 'aria-pressed': String(pos === 'adjective') },
  active: pos === 'adjective',
  getAttribute(name) { return this.attributes[name] || null; },
  setAttribute(name, value) { this.attributes[name] = value; },
  classList: {
    toggle(name, value) {
      if (name === 'is-active') buttons.find(button => button.pos === pos).active = Boolean(value);
    }
  },
  dataset: {},
  closest(selector) { return selector === '.word-card' ? card : null; }
}));
const groups = positions.map(pos => ({
  pos,
  selected: pos === 'adjective',
  hidden: false,
  attributes: { 'data-pos-group': pos },
  getAttribute(name) { return this.attributes[name] || null; },
  classList: { toggle(name, value) { if (name === 'is-selected') groups.find(group => group.pos === pos).selected = Boolean(value); } }
}));
const card = {
  getAttribute(name) { return name === 'data-compact-meanings' ? 'false' : null; },
  querySelectorAll(selector) {
    if (selector === '[data-pos-select]') return buttons;
    if (selector === '[data-pos-group]') return groups;
    return [];
  }
};

for (const pos of [...positions, ...positions, 'noun', 'adjective']) {
  const button = buttons.find(item => item.pos === pos);
  clickHandler({ target: { closest(selector) { return selector === '[data-pos-select]' ? button : null; } } });
  assert.equal(button.active, true, pos + ' button should be active');
  assert.equal(button.attributes['aria-pressed'], 'true', pos + ' button should expose pressed state');
  assert.equal(groups.find(group => group.pos === pos).selected, true, pos + ' group should be highlighted');
  assert.equal(groups.find(group => group.pos === pos).hidden, false, pos + ' group should be visible');
  assert.equal(groups.filter(group => !group.hidden).length, 4, 'all four POS groups should remain visible');
  assert.equal(groups.filter(group => group.selected).length, 1, 'exactly one POS group should be highlighted');
  assert.equal(groups.length, 4, 'all POS groups must remain present after switching');
}

console.log('Light WordCard prototype checks passed: 15 meanings, 4 visible POS groups, original definition displayed, one card, repeatable navigation.');

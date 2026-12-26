const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const { JSDOM } = require('jsdom');
const WordSenses = require('../word-sense-loader');

const root = path.resolve(__dirname, '..');
const wordCardSource = fs.readFileSync(path.join(root, 'word-card.js'), 'utf8');

function approvedTestMeaning(id, partOfSpeech, definition) {
  return {
    id,
    partOfSpeech,
    definition,
    examples: ['This is a synthetic browser-test example.'],
    usageNotes: [],
    synonyms: [],
    antonyms: [],
    verification: 'verified',
    sources: ['https://dictionary.example.test/synthetic-fixture']
  };
}

function renderAtViewport(width) {
  const dom = new JSDOM('<!doctype html><html><head></head><body></body></html>', {
    runScripts: 'outside-only',
    pretendToBeVisual: true,
    url: 'https://boku.test/'
  });
  Object.defineProperty(dom.window, 'innerWidth', { configurable: true, value: width });
  dom.window.eval(wordCardSource);

  const legacy = {
    id: 'v-office',
    word: 'office',
    definition: 'a room or building used for work',
    chunks: ['of', 'fice'],
    root: 'office'
  };
  const payload = {
    schemaVersion: 1,
    words: {
      office: {
        expected_legacy_definition: legacy.definition,
        legacy_definition_pos: 'noun',
        legacy_definition_action: 'preserve',
        additional_meanings: [
          approvedTestMeaning('office-position-test', 'noun', 'A position of authority in an organisation.'),
          approvedTestMeaning('office-duty-test', 'noun', 'A duty or role held as part of an organisation.'),
          approvedTestMeaning('office-appoint-verb-test', 'verb', 'To appoint someone to an official position.')
        ]
      }
    }
  };

  const merge = WordSenses.mergeWords([legacy], payload);
  assert.equal(merge.applied, 1, 'synthetic fixture should hydrate in the isolated test');
  assert.equal(legacy.definition, 'a room or building used for work', 'legacy definition must remain unchanged');

  const record = dom.window.BokuWordCard.createRecord('office', {}, legacy);
  const html = dom.window.BokuWordCard.render(record);
  const container = dom.window.document.createElement('div');
  container.innerHTML = html;
  dom.window.document.body.appendChild(container);

  const card = container.querySelector('.word-card');
  assert.ok(card, 'WordCard should render');
  assert.equal(card.querySelectorAll('[data-meaning-id]').length, 4, 'legacy meaning plus three fixture meanings should render');
  assert.equal(card.querySelector('[data-meaning-id="office-legacy"] .definition').textContent, legacy.definition);
  assert.equal(card.querySelector('[data-meaning-id="office-position-test"] .definition').textContent, 'A position of authority in an organisation.');
  assert.equal(card.querySelector('[data-pos-group="noun"]').hidden, false);

  const posTab = card.querySelector('[data-pos-select="noun"]');
  assert.ok(posTab, 'POS selector should be present');
  const verbTab = card.querySelector('[data-pos-select="verb"]');
  assert.ok(verbTab, 'second POS selector should be present');
  verbTab.click();
  assert.equal(card.querySelector('[data-pos-group="verb"]').hidden, false, 'clicking the verb selector reveals the verb meaning group');
  assert.equal(card.querySelector('[data-pos-group="noun"]').hidden, true, 'selecting verb hides the noun group');
  assert.equal(verbTab.getAttribute('aria-pressed'), 'true', 'selected POS exposes its pressed state');
  posTab.dispatchEvent(new dom.window.KeyboardEvent('keydown', { key: 'Enter', bubbles: true }));
  assert.equal(card.querySelector('[data-pos-group="noun"]').hidden, false, 'Enter returns to the noun group');
  assert.equal(card.querySelector('[data-pos-group="verb"]').hidden, true, 'keyboard POS selection hides the other group');
  assert.equal(posTab.getAttribute('aria-pressed'), 'true', 'keyboard selection updates the accessible state');

  const summary = card.querySelector('.word-meanings-more summary');
  assert.ok(summary, 'more-than-two meanings should use the expandable meanings control');
  summary.parentElement.open = true;
  assert.equal(summary.parentElement.querySelectorAll('[data-meaning-id]').length, 1, 'the remaining meaning should be available in the expanded section');

  const result = {
    width,
    viewportWidth: dom.window.innerWidth,
    cardCount: container.querySelectorAll('.word-card').length,
    meaningCount: card.querySelectorAll('[data-meaning-id]').length,
    posTabCount: card.querySelectorAll('[data-pos-select]').length,
    legacyDefinitionPreserved: legacy.definition === 'a room or building used for work',
    expandedMeaningAvailable: Boolean(card.querySelector('[data-meaning-id="office-duty-test"]'))
  };
  dom.window.close();
  return result;
}

test('WordSense fixture hydrates and renders through the shared WordCard on desktop and mobile viewports', () => {
  // These are synthetic, test-only records. They are not editorial approvals or production data.
  const desktop = renderAtViewport(1440);
  const mobile = renderAtViewport(390);
  for (const result of [desktop, mobile]) {
    assert.equal(result.viewportWidth, result.width, 'test DOM should use the requested viewport width');
    assert.equal(result.cardCount, 1);
    assert.equal(result.meaningCount, 4);
    assert.equal(result.posTabCount, 2);
    assert.equal(result.legacyDefinitionPreserved, true);
    assert.equal(result.expandedMeaningAvailable, true);
  }
  assert.deepEqual(
    { meanings: desktop.meaningCount, posTabs: desktop.posTabCount },
    { meanings: mobile.meaningCount, posTabs: mobile.posTabCount },
    'desktop and mobile viewports must receive the same sense data and shared WordCard markup'
  );
});

test('production WordSense data remains empty while only synthetic fixtures are exercised', () => {
  const productionPayload = JSON.parse(fs.readFileSync(path.join(root, 'word-senses.json'), 'utf8'));
  assert.equal(productionPayload.schemaVersion, 1);
  assert.deepEqual(productionPayload.words, {});
});

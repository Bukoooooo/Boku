const assert = require('node:assert/strict');
const fs = require('node:fs');
const http = require('node:http');
const path = require('node:path');
const test = require('node:test');
const { chromium } = require('playwright');

const root = path.resolve(__dirname, '..');
const productionPayload = JSON.parse(fs.readFileSync(path.join(root, 'word-senses.json'), 'utf8'));
const vocabulary = JSON.parse(fs.readFileSync(path.join(root, 'vocabulary.json'), 'utf8'));
const officeEntry = vocabulary.find(entry => Array.isArray(entry) && String(entry[0]).toLowerCase() === 'office');
assert.ok(officeEntry, 'office must exist in the current vocabulary fixture');
const fixture = {
  schemaVersion: 1,
  words: {
    Office: {
      expected_legacy_definition: officeEntry[2],
      legacy_definition_pos: 'noun',
      legacy_definition_action: 'preserve',
      additional_meanings: [
        {
          id: 'office-position-browser-test',
          partOfSpeech: 'noun',
          definition: 'A position of authority in an organisation.',
          examples: ['She was elected to public office.'],
          usageNotes: [],
          synonyms: [],
          antonyms: [],
          verification: 'verified',
          sources: ['https://dictionary.example.test/office-position']
        },
        {
          id: 'office-duty-browser-test',
          partOfSpeech: 'noun',
          definition: 'A duty or role held as part of an organisation.',
          examples: ['He accepted the office of treasurer.'],
          usageNotes: [],
          synonyms: [],
          antonyms: [],
          verification: 'verified',
          sources: ['https://dictionary.example.test/office-duty']
        },
        {
          id: 'office-appoint-browser-test',
          partOfSpeech: 'verb',
          definition: 'To appoint someone to an official position.',
          examples: ['The committee officered the new board.'],
          usageNotes: [],
          synonyms: [],
          antonyms: [],
          verification: 'verified',
          sources: ['https://dictionary.example.test/office-appoint']
        }
      ]
    },
    Affection: {
      expected_legacy_definition: vocabulary.find(entry => Array.isArray(entry) && String(entry[0]).toLowerCase() === 'affection')[2],
      legacy_definition_pos: 'noun',
      legacy_definition_action: 'preserve',
      additional_meanings: [
        {
          id: 'affection-review-required-browser-test',
          partOfSpeech: 'noun',
          definition: 'A synthetic meaning that must remain blocked until editorial review.',
          examples: [],
          usageNotes: [],
          synonyms: [],
          antonyms: [],
          verification: 'review_required',
          sources: ['https://dictionary.example.test/affection-review-required']
        }
      ]
    },
    Absolute: {
      expected_legacy_definition: vocabulary.find(entry => Array.isArray(entry) && String(entry[0]).toLowerCase() === 'absolute')[2],
      legacy_definition_pos: 'adjective',
      legacy_definition_action: 'preserve',
      additional_meanings: [
        {
          id: 'absolute-duplicate-browser-test',
          partOfSpeech: 'adjective',
          definition: 'A synthetic meaning with a deliberately duplicated ID.',
          examples: [],
          usageNotes: [],
          synonyms: [],
          antonyms: [],
          verification: 'verified',
          sources: ['https://dictionary.example.test/absolute-duplicate']
        },
        {
          id: 'absolute-duplicate-browser-test',
          partOfSpeech: 'adjective',
          definition: 'A second synthetic meaning that reuses the same ID.',
          examples: [],
          usageNotes: [],
          synonyms: [],
          antonyms: [],
          verification: 'verified',
          sources: ['https://dictionary.example.test/absolute-duplicate-second']
        }
      ]
    },
    Adult: {
      expected_legacy_definition: vocabulary.find(entry => Array.isArray(entry) && String(entry[0]).toLowerCase() === 'adult')[2],
      legacy_definition_pos: 'adjective',
      legacy_definition_action: 'preserve',
      additional_meanings: [
        {
          id: 'office-position-browser-test',
          partOfSpeech: 'adjective',
          definition: 'A synthetic meaning that deliberately reuses an ID already accepted for office.',
          examples: [],
          usageNotes: [],
          synonyms: [],
          antonyms: [],
          verification: 'verified',
          sources: ['https://dictionary.example.test/adult-cross-word-duplicate']
        }
      ]
    },
    ZZTestMissing: {
      expected_legacy_definition: 'A deliberately unknown test-only headword.',
      legacy_definition_pos: 'noun',
      legacy_definition_action: 'preserve',
      additional_meanings: [
        {
          id: 'zztestmissing-browser-test',
          partOfSpeech: 'noun',
          definition: 'This headword does not exist in the vocabulary.',
          examples: [],
          usageNotes: [],
          synonyms: [],
          antonyms: [],
          verification: 'verified',
          sources: ['https://dictionary.example.test/unknown-headword']
        }
      ]
    }
  }
};

let server;
let browser;

test('the full Boku app loads a synthetic WordSense payload and renders it through the real WordCard on desktop and mobile', { timeout: 90000 }, async t => {
  assert.deepEqual(productionPayload.words, {}, 'the production WordSense store must remain empty');
  server = http.createServer((req, res) => {
    const pathname = decodeURIComponent(new URL(req.url, 'http://localhost').pathname);
    const relative = pathname === '/' ? 'index.html' : pathname.replace(/^\/+/, '');
    if (relative === 'word-senses.json') {
      res.writeHead(200, { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' });
      res.end(JSON.stringify(fixture));
      return;
    }
    const filePath = path.resolve(root, relative);
    if (!filePath.startsWith(root + path.sep) && filePath !== path.join(root, 'index.html')) {
      res.writeHead(403).end('Forbidden');
      return;
    }
    fs.stat(filePath, (statError, stat) => {
      if (statError || !stat.isFile()) {
        res.writeHead(404).end('Not found');
        return;
      }
      const ext = path.extname(filePath);
      const mime = ext === '.html' ? 'text/html; charset=utf-8'
        : ext === '.js' ? 'text/javascript; charset=utf-8'
        : ext === '.json' ? 'application/json; charset=utf-8'
        : ext === '.css' ? 'text/css; charset=utf-8'
        : ext === '.webmanifest' ? 'application/manifest+json; charset=utf-8'
        : 'application/octet-stream';
      res.writeHead(200, { 'Content-Type': mime, 'Cache-Control': 'no-store' });
      fs.createReadStream(filePath).pipe(res);
    });
  });

  await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
  const origin = 'http://127.0.0.1:' + server.address().port;
  browser = await chromium.launch({ headless: true });
  t.after(async () => {
    if (browser) await browser.close();
    if (server) await new Promise(resolve => server.close(resolve));
  });

  const context = await browser.newContext({
    serviceWorkers: 'block',
    viewport: { width: 1440, height: 1000 }
  });
  const page = await context.newPage();
  await page.goto(origin + '/index.html', { waitUntil: 'domcontentloaded' });
  await page.waitForFunction(() => {
    const office = words.find(item => item && item.word.toLowerCase() === 'office');
    const affection = words.find(item => item && item.word.toLowerCase() === 'affection');
    const absolute = words.find(item => item && item.word.toLowerCase() === 'absolute');
    const adult = words.find(item => item && item.word.toLowerCase() === 'adult');
    return Boolean(office && Array.isArray(office.meanings) && office.meanings.length === 4 && affection && absolute && adult);
  }, { timeout: 20000 });

  for (const width of [1440, 390]) {
    await page.setViewportSize({ width, height: 900 });
    await page.evaluate(() => openWordCard('office'));
    const state = await page.evaluate(() => {
      const office = words.find(item => item && item.word.toLowerCase() === 'office');
      const affection = words.find(item => item && item.word.toLowerCase() === 'affection');
      const absolute = words.find(item => item && item.word.toLowerCase() === 'absolute');
      const adult = words.find(item => item && item.word.toLowerCase() === 'adult');
      const card = document.querySelector('#featuredWordCard .word-card');
      return {
        viewportWidth: innerWidth,
        definition: office.definition,
        affectionDefinition: affection.definition,
        affectionMeanings: Array.isArray(affection.meanings) ? affection.meanings.length : 0,
        absoluteDefinition: absolute.definition,
        absoluteMeanings: Array.isArray(absolute.meanings) ? absolute.meanings.length : 0,
        adultDefinition: adult.definition,
        adultMeanings: Array.isArray(adult.meanings) ? adult.meanings.length : 0,
        unknownHeadwordCreated: words.some(item => item && item.word.toLowerCase() === 'zztestmissing'),
        meaningCount: office.meanings.length,
        cardMeaningCount: card ? card.querySelectorAll('[data-meaning-id]').length : 0,
        nounMeaning: card && card.querySelector('[data-meaning-id="office-position-browser-test"] .definition')?.textContent,
        verbTab: Boolean(card && card.querySelector('[data-pos-select="verb"]')),
        expandable: Boolean(card && card.querySelector('.word-meanings-more summary')),
        cardBounds: card ? (() => { const rect = card.getBoundingClientRect(); return { left: rect.left, right: rect.right, width: rect.width, height: rect.height }; })() : null
      };
    });
    assert.equal(state.viewportWidth, width);
    assert.equal(state.definition, officeEntry[2], 'legacy definition must remain unchanged');
    assert.equal(state.affectionDefinition, vocabulary.find(entry => String(entry[0]).toLowerCase() === 'affection')[2], 'second legacy definition must remain unchanged');
    assert.equal(state.affectionMeanings, 0, 'review-required meaning must not become a live WordCard meaning');
    assert.equal(state.absoluteDefinition, vocabulary.find(entry => String(entry[0]).toLowerCase() === 'absolute')[2], 'malformed record must preserve its legacy definition');
    assert.equal(state.absoluteMeanings, 0, 'within-record duplicate-ID record must be rejected without partial meanings');
    assert.equal(state.adultDefinition, vocabulary.find(entry => String(entry[0]).toLowerCase() === 'adult')[2], 'cross-headword duplicate must preserve the second legacy definition');
    assert.equal(state.adultMeanings, 0, 'a later headword cannot reuse an ID already accepted for another word');
    assert.equal(state.unknownHeadwordCreated, false, 'unknown headword must not be added to the vocabulary');
    assert.equal(state.meaningCount, 4);
    assert.equal(state.cardMeaningCount, 4, 'real app WordCard should render legacy plus three synthetic meanings');
    assert.equal(state.nounMeaning, 'A position of authority in an organisation.');
    assert.equal(state.verbTab, true);
    assert.equal(state.expandable, true);
    assert.ok(state.cardBounds && state.cardBounds.width > 0 && state.cardBounds.height > 0, 'real WordCard should have a measurable layout box');
    assert.ok(state.cardBounds.left >= -1, 'WordCard should not overflow the left viewport edge');
    assert.ok(state.cardBounds.right <= width + 1, 'WordCard should not overflow the right viewport edge');

    await page.locator('#featuredWordCard [data-pos-select="verb"]').click();
    assert.equal(await page.locator('#featuredWordCard [data-pos-group="verb"]').isVisible(), true);
    await page.locator('#featuredWordCard [data-pos-select="noun"]').press('Enter');
    assert.equal(await page.locator('#featuredWordCard [data-pos-group="noun"]').isVisible(), true);
  }

  await context.close();
  assert.deepEqual(productionPayload.words, {}, 'browser fixture must not modify production WordSense data');
});

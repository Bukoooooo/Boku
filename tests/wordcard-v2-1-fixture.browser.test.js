const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const { JSDOM } = require('jsdom');

const root = path.resolve(__dirname, '..');
const fixture = JSON.parse(fs.readFileSync(path.join(root, 'tests/fixtures/wordcard-v2-1-synthetic-12.json'), 'utf8'));
const wordCardSource = fs.readFileSync(path.join(root, 'word-card.js'), 'utf8');

function auditRecord(record) {
  const sourceIds = new Set(record.sources.map(source => source.id));
  const issues = [];
  const owners = new Map();
  const checkIds = (ids, label) => (ids || []).forEach(id => {
    if (!sourceIds.has(id)) issues.push(label + ': unresolved source ' + id);
  });

  record.meanings.forEach(meaning => {
    checkIds(meaning.sourceIds, meaning.id + ' meaning');
    meaning.senseMappings.forEach(mapping => {
      checkIds(mapping.sourceIds, meaning.id + ' sense mapping');
      const ownersForKey = owners.get(mapping.senseKey) || [];
      ownersForKey.push(meaning.id);
      owners.set(mapping.senseKey, ownersForKey);
    });
  });
  record.grammar.usages.forEach(usage => checkIds(usage.sourceIds, usage.id + ' grammar usage'));
  record.senseKeyReuse.forEach(reuse => checkIds(reuse.sourceIds, reuse.senseKey + ' reuse'));
  record.senseKeyCollisions.forEach(collision => checkIds(collision.sourceIds, collision.senseKey + ' collision'));

  owners.forEach((meaningIds, senseKey) => {
    const uniqueOwners = [...new Set(meaningIds)];
    if (uniqueOwners.length < 2) return;
    const reuse = record.senseKeyReuse.find(item => item.senseKey === senseKey);
    const valid = reuse
      && reuse.reuseStatus === 'intentional_subdivision'
      && [...new Set(reuse.meaningIds)].sort().join('|') === uniqueOwners.slice().sort().join('|');
    if (!valid) issues.push('unresolved duplicate sense key: ' + senseKey);
  });
  return issues;
}

test('loads all 12 synthetic v2.1 records through the browser WordCard renderer', () => {
  const dom = new JSDOM('<!doctype html><html><head></head><body></body></html>', {
    url: 'https://boku.test/',
    runScripts: 'outside-only',
    pretendToBeVisual: true
  });
  dom.window.eval(wordCardSource);
  const WordCard = dom.window.BokuWordCard;
  assert.ok(WordCard, 'WordCard browser API should initialize');

  const rendered = new Map();
  fixture.records.forEach(item => {
    const metadata = { grammar: item.grammar, posVerification: 'synthetic-test-only' };
    const state = { ...item, sources: fixture.sources, word: item.word };
    const record = WordCard.createRecord(item.word, metadata, state);
    const host = dom.window.document.createElement('div');
    host.innerHTML = WordCard.render(record);
    dom.window.document.body.appendChild(host);
    rendered.set(item.word, { record, host, card: host.querySelector('.word-card') });
  });

  assert.equal(rendered.size, 12, 'all fixture records must be loaded');
  assert.equal(dom.window.document.querySelectorAll('.word-card').length, 12, 'all 12 WordCards must render');

  for (const [word, item] of rendered) {
    assert.ok(item.card, word + ' should render a WordCard');
    assert.equal(item.record.schemaVersion, 2);
    assert.deepEqual(Array.from(auditRecord(item.record)), word === 'fixture-epsilon' ? ['unresolved duplicate sense key: fixture-epsilon%1:00:00::'] : [], word + ' source and sense-key audit');
    assert.equal(item.card.querySelectorAll('.word-meaning').length, item.record.meanings.filter(meaning => meaning.definition).length, word + ' should render every defined meaning');
    assert.ok([...item.card.querySelectorAll('[data-pos-group]')].every(group => !group.hidden), word + ' should show all POS groups by default');
  }

  const beta = rendered.get('fixture-beta').record;
  assert.equal(beta.meanings[0].senseMappings.length, 2, 'multi-key mappings must not be truncated');
  assert.deepEqual(Array.from(beta.meanings[0].senseMappings, mapping => mapping.mappingStatus), ['exact', 'partial']);

  const delta = rendered.get('fixture-delta').record;
  assert.equal(delta.meanings[0].senseMappings[0].mappingStatus, 'held');

  const epsilon = rendered.get('fixture-epsilon').record;
  assert.equal(epsilon.senseKeyCollisions[0].resolutionStatus, 'unresolved', 'unresolved collisions remain explicit');

  const zeta = rendered.get('fixture-zeta').record;
  assert.equal(zeta.senseKeyReuse[0].reuseStatus, 'intentional_subdivision');
  assert.deepEqual(Array.from(zeta.senseKeyReuse[0].meaningIds).sort(), ['zeta-one', 'zeta-two']);

  const eta = rendered.get('fixture-eta').record;
  assert.equal(eta.meanings[0].senseMappings[0].mappingStatus, 'unresolved', 'legacy singular senseKey adapts conservatively');
  assert.match(eta.meanings[0].senseMappings[0].note, /Migrated from legacy singular senseKey/);

  const theta = rendered.get('fixture-theta').record;
  assert.deepEqual(Array.from(theta.meanings[0].sourceIds), ['source-synthetic-fixture']);
  assert.equal(theta.meanings[0].senseMappings.length, 0, 'headword-level sources must not be upgraded to sense mappings');

  const iota = rendered.get('fixture-iota');
  assert.equal(iota.record.relationships.inflectionRelationIds[0], 'iota-past');
  assert.equal(iota.record.inflectionForms[0].relationType, 'inflected_form_of');
  assert.match(iota.card.innerHTML, /aria-label="Inflection forms"/);
  assert.doesNotMatch(iota.card.innerHTML, /synthetic-family.*inflected_form_of/);

  const kappa = rendered.get('fixture-kappa');
  assert.equal(kappa.record.grammar.usages.length, 1);
  assert.match(kappa.card.innerHTML, /word-grammar-usages/);
  assert.match(kappa.card.innerHTML, /kappa something/);

  const lambda = rendered.get('fixture-lambda');
  assert.match(lambda.card.innerHTML, /word-meaning-group-unclassified/);
  assert.match(lambda.card.innerHTML, /Meaning awaiting POS review/);

  const kappaGroups = rendered.get('fixture-kappa').card.querySelectorAll('[data-pos-group]');
  assert.equal(kappaGroups.length, 2, 'two POS meanings should create two visible groups');
  assert.ok([...kappaGroups].every(group => !group.hidden));

  const mu = rendered.get('fixture-mu');
  assert.equal(mu.card.querySelectorAll('.word-meaning').length, 3);
  const nounTab = mu.card.querySelector('[data-pos-select="noun"]');
  assert.ok(nounTab, 'multi-POS record should expose noun navigation');
  nounTab.click();
  assert.ok([...mu.card.querySelectorAll('[data-pos-group]')].every(group => !group.hidden), 'clicking a POS label must not hide other groups in Main WordCard');
  assert.equal(mu.card.querySelectorAll('.word-meaning').length, 3);

  const compactHost = dom.window.document.createElement('div');
  compactHost.innerHTML = WordCard.render(mu.record, { compactMeanings: true });
  const compact = compactHost.querySelector('.word-card');
  assert.ok([...compact.querySelectorAll('[data-pos-group]')].filter(group => !group.hidden).length === 1, 'compact secondary cards show only their active group');
  assert.match(compact.innerHTML, /word-meanings-more/, 'compact secondary cards retain the two-meaning preview and disclosure');

  dom.window.close();
});

test('synthetic v2.1 fixture is exactly 12 records and contains no external dictionary content', () => {
  assert.equal(fixture.records.length, 12);
  assert.equal(fixture.records.reduce((n, record) => n + record.meanings.length, 0), 18);
  assert.equal(fixture.sources.length, 1);
  assert.equal(fixture.sources[0].rightsStatus, 'test_only');
  assert.ok(fixture.records.every(record => record.meanings.every(meaning => !/Cambridge|Oxford|Collins|Merriam|WordNet/i.test(meaning.definition))));
});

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


test('loads a synthetic 89-headword v2.1 migration-scale fixture with exact v7 dimensions', () => {
  const dom = new JSDOM('<!doctype html><html><head></head><body></body></html>', {
    url: 'https://boku.test/',
    runScripts: 'outside-only',
    pretendToBeVisual: true
  });
  dom.window.eval(wordCardSource);
  const WordCard = dom.window.BokuWordCard;
  const source = {
    id: 'source-synthetic-scale',
    sourceType: 'manual_research',
    title: 'Synthetic migration-scale fixture',
    license: 'Synthetic test data; no external source',
    attribution: ['Generated only for regression testing'],
    evidenceScope: 'other',
    rightsStatus: 'test_only'
  };
  let meaningOrdinal = 0;
  let mappingOrdinal = 0;
  const records = Array.from({ length: 89 }, (_, recordIndex) => {
    const word = 'scale-fixture-' + String(recordIndex + 1).padStart(3, '0');
    const count = recordIndex < 38 ? 2 : 1;
    const meanings = Array.from({ length: count }, (_, localIndex) => {
      const ordinal = meaningOrdinal++;
      const id = word + '-meaning-' + (localIndex + 1);
      const mappingCount = ordinal < 19 ? 2 : 1;
      const senseMappings = Array.from({ length: mappingCount }, (_, mappingIndex) => {
        const current = mappingOrdinal++;
        let senseKey = word + '%' + ordinal + ':' + mappingIndex + '::';
        let mappingStatus = current < 7 ? 'partial' : (current === 7 ? 'held' : 'candidate');
        let sourceIds = current === 7 ? [] : ['source-synthetic-scale'];
        let note = '';
        if (recordIndex === 0 && localIndex < 2 && mappingIndex === 0) senseKey = 'scale-reuse-one%1:00:00::';
        if (recordIndex === 1 && localIndex < 2 && mappingIndex === 0) senseKey = 'scale-reuse-two%1:00:00::';
        if (current >= 8 && current <= 11) note = 'Synthetic stale-key replacement candidate; manual review required.';
        return { senseKey, mappingStatus, sourceIds, note };
      });
      return {
        id,
        partOfSpeech: 'noun',
        definition: 'Synthetic migration-scale meaning ' + ordinal + '.',
        examples: [],
        usageNotes: [],
        senseMappings,
        sourceIds: ordinal < 15 ? ['source-synthetic-scale'] : [],
        verification: 'review-required'
      };
    });
    const senseKeyReuse = recordIndex === 0
      ? [{ senseKey: 'scale-reuse-one%1:00:00::', meaningIds: [word + '-meaning-1', word + '-meaning-2'], reuseStatus: 'intentional_subdivision', sourceIds: ['source-synthetic-scale'], note: 'Synthetic intentional reuse pair.' }]
      : recordIndex === 1
        ? [{ senseKey: 'scale-reuse-two%1:00:00::', meaningIds: [word + '-meaning-1', word + '-meaning-2'], reuseStatus: 'intentional_subdivision', sourceIds: ['source-synthetic-scale'], note: 'Synthetic intentional reuse pair.' }]
        : [];
    return { word, grammar: { partsOfSpeech: ['noun'] }, meanings, sources: [source], senseKeyReuse, senseKeyCollisions: [] };
  });

  assert.equal(records.length, 89);
  assert.equal(meaningOrdinal, 127);
  assert.equal(mappingOrdinal, 146);

  const rendered = records.map(item => {
    const record = WordCard.createRecord(item.word, { grammar: item.grammar }, item);
    const host = dom.window.document.createElement('div');
    host.innerHTML = WordCard.render(record);
    dom.window.document.body.appendChild(host);
    assert.deepEqual(Array.from(auditRecord(record)), [], item.word + ' should pass source and duplicate-key audit');
    assert.ok(record.meanings.every(meaning => meaning.verification === 'review-required'));
    assert.ok([...host.querySelectorAll('[data-pos-group]')].every(group => !group.hidden));
    return record;
  });

  const meanings = rendered.flatMap(record => record.meanings);
  const mappings = meanings.flatMap(meaning => meaning.senseMappings);
  const statuses = mappings.reduce((result, mapping) => {
    result[mapping.mappingStatus] = (result[mapping.mappingStatus] || 0) + 1;
    return result;
  }, {});
  assert.equal(dom.window.document.querySelectorAll('.word-card').length, 89);
  assert.equal(meanings.length, 127);
  assert.equal(mappings.length, 146);
  assert.deepEqual(statuses, { partial: 7, held: 1, candidate: 138 });
  assert.equal(meanings.filter(meaning => meaning.sourceIds.length).length, 15);
  assert.equal(meanings.filter(meaning => !meaning.sourceIds.length).length, 112);
  assert.equal(rendered.reduce((n, record) => n + record.senseKeyReuse.length, 0), 2);
  assert.equal(rendered.reduce((n, record) => n + record.senseKeyCollisions.length, 0), 0);
  dom.window.close();
});


test('loads the reviewed 24-meaning v2.1 structure using synthetic-only records', () => {
  const reviewedFixture = JSON.parse(fs.readFileSync(path.join(root, 'tests/fixtures/wordcard-v2-1-reviewed-24-meaning-synthetic.json'), 'utf8'));
  const dom = new JSDOM('<!doctype html><html><head></head><body></body></html>', {
    url: 'https://boku.test/',
    runScripts: 'outside-only',
    pretendToBeVisual: true
  });
  dom.window.eval(wordCardSource);
  const WordCard = dom.window.BokuWordCard;
  const rendered = new Map();
  reviewedFixture.records.forEach(item => {
    const metadata = { grammar: item.grammar, posVerification: 'synthetic-test-only' };
    const state = { ...item, sources: reviewedFixture.sources, word: item.word };
    const record = WordCard.createRecord(item.word, metadata, state);
    const host = dom.window.document.createElement('div');
    host.innerHTML = WordCard.render(record);
    dom.window.document.body.appendChild(host);
    rendered.set(item.word, { record, card: host.querySelector('.word-card') });
  });

  assert.equal(rendered.size, 12);
  assert.equal(dom.window.document.querySelectorAll('.word-card').length, 12);
  let meaningCount = 0;
  let mappingCount = 0;
  const statusCounts = { exact: 0, candidate: 0, partial: 0, held: 0, unresolved: 0 };
  for (const [word, item] of rendered) {
    assert.ok(item.card, word + ' should render');
    assert.deepEqual(Array.from(auditRecord(item.record)), [], word + ' should pass source and duplicate-key audit');
    meaningCount += item.record.meanings.length;
    mappingCount += item.record.meanings.reduce((n, meaning) => n + meaning.senseMappings.length, 0);
    item.record.meanings.forEach(meaning => meaning.senseMappings.forEach(mapping => statusCounts[mapping.mappingStatus]++));
    assert.equal(item.card.querySelectorAll('.word-meaning').length, item.record.meanings.length);
    assert.ok([...item.card.querySelectorAll('[data-pos-group]')].every(group => !group.hidden));
    assert.ok(item.record.meanings.every(meaning => meaning.verification === 'pending'));
  }
  assert.equal(meaningCount, 24);
  assert.equal(mappingCount, 27);
  assert.deepEqual(statusCounts, { exact: 22, candidate: 5, partial: 0, held: 0, unresolved: 0 });
  assert.equal(reviewedFixture.senseKeyReuse.length, 3);
  assert.equal(reviewedFixture.heldSenseDecisions.length, 4);
  assert.equal(reviewedFixture.sources.length, 1);
  assert.equal(reviewedFixture.sources[0].rightsStatus, 'test_only');
  assert.ok(reviewedFixture.records.every(record => record.word.startsWith('fixture-reviewed-')));
  dom.window.close();
});

test('reviewed synthetic fixture contains no external dictionary text or real sense keys', () => {
  const reviewedFixture = JSON.parse(fs.readFileSync(path.join(root, 'tests/fixtures/wordcard-v2-1-reviewed-24-meaning-synthetic.json'), 'utf8'));
  const serialized = JSON.stringify(reviewedFixture);
  assert.equal(reviewedFixture.records.length, 12);
  assert.equal(reviewedFixture.records.reduce((n, record) => n + record.meanings.length, 0), 24);
  assert.equal(reviewedFixture.sources.length, 1);
  assert.equal(reviewedFixture.sources[0].rightsStatus, 'test_only');
  assert.doesNotMatch(serialized, /dictionary\.cambridge|collinsdictionary|oxfordlearners|WordNet 3\.[01]|Cambridge Learner/i);
  assert.ok(reviewedFixture.records.every(record => record.word.startsWith('fixture-reviewed-')));
});


test('loads the current v17-scale 89-headword structure with complete synthetic source coverage', () => {
  const scaleFixture = JSON.parse(fs.readFileSync(path.join(root, 'tests/fixtures/wordcard-v2-1-v17-scale-synthetic-89.json'), 'utf8'));
  const dom = new JSDOM('<!doctype html><html><head></head><body></body></html>', {
    url: 'https://boku.test/',
    runScripts: 'outside-only',
    pretendToBeVisual: true
  });
  dom.window.eval(wordCardSource);
  const WordCard = dom.window.BokuWordCard;
  let meaningCount = 0;
  let mappingCount = 0;
  const statuses = { exact: 0, candidate: 0, partial: 0, held: 0, unresolved: 0 };
  const ids = new Set(scaleFixture.sources.map(source => source.id));
  scaleFixture.records.forEach(item => {
    const record = WordCard.createRecord(item.word, { grammar: item.grammar }, item);
    const host = dom.window.document.createElement('div');
    host.innerHTML = WordCard.render(record);
    dom.window.document.body.appendChild(host);
    assert.ok(host.querySelector('.word-card'), item.word + ' should render');
    assert.deepEqual(Array.from(auditRecord(record)), [], item.word + ' should pass source and duplicate-key audit');
    meaningCount += record.meanings.length;
    record.meanings.forEach(meaning => {
      assert.equal(meaning.verification, 'pending');
      assert.equal(meaning.researchVerificationStatus, 'review-required');
      assert.ok(meaning.sourceIds.length > 0);
      assert.ok(meaning.sourceIds.every(id => ids.has(id)));
      meaning.senseMappings.forEach(mapping => {
        mappingCount++;
        statuses[mapping.mappingStatus]++;
        assert.ok(mapping.sourceIds.length > 0);
        assert.ok(mapping.sourceIds.every(id => ids.has(id)));
      });
    });
    assert.ok([...host.querySelectorAll('[data-pos-group]')].every(group => !group.hidden));
  });
  assert.equal(scaleFixture.records.length, 89);
  assert.equal(dom.window.document.querySelectorAll('.word-card').length, 89);
  assert.equal(meaningCount, 138);
  assert.equal(mappingCount, 154);
  assert.deepEqual(statuses, { exact: 4, candidate: 149, partial: 1, held: 0, unresolved: 0 });
  assert.equal(scaleFixture.heldSenseDecisions.length, 46);
  assert.equal(scaleFixture.senseKeyReuse.length, 2);
  assert.equal(scaleFixture.senseKeyCollisions.length, 0);
  assert.equal(scaleFixture.records.flatMap(record => record.meanings).filter(meaning => !meaning.senseMappings.length).length, 0);
  assert.equal(scaleFixture.sources.length, 1);
  assert.equal(scaleFixture.sources[0].rightsStatus, 'test_only');
  assert.ok(scaleFixture.records.every(record => record.word.startsWith('scale-v17-')));
  dom.window.close();
});

test('v17-scale synthetic fixture contains no real words, dictionary text, or external sources', () => {
  const scaleFixture = JSON.parse(fs.readFileSync(path.join(root, 'tests/fixtures/wordcard-v2-1-v17-scale-synthetic-89.json'), 'utf8'));
  const serialized = JSON.stringify(scaleFixture);
  assert.equal(scaleFixture.records.length, 89);
  assert.equal(scaleFixture.records.reduce((n, record) => n + record.meanings.length, 0), 138);
  assert.equal(scaleFixture.sources.length, 1);
  assert.equal(scaleFixture.sources[0].rightsStatus, 'test_only');
  assert.doesNotMatch(serialized, /dictionary\.cambridge|collinsdictionary|oxfordlearners|WordNet 3\.[01]/i);
  assert.ok(scaleFixture.records.every(record => record.word.startsWith('scale-v17-')));
});

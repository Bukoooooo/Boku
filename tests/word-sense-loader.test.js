const assert = require('node:assert/strict');
const test = require('node:test');
const WordSenses = require('../word-sense-loader');

function word(word, definition, meanings) {
  const value = { id: 'v-' + word, word, definition, chunks: [word], root: word };
  if (meanings) value.meanings = meanings;
  return value;
}

function sense(id, definition, overrides = {}) {
  return {
    id,
    partOfSpeech: 'noun',
    definition,
    examples: ['A clear example.'],
    usageNotes: [],
    synonyms: [],
    antonyms: [],
    verification: 'verified',
    sources: ['https://dictionary.example.test/entry'],
    ...overrides
  };
}

function payload(words) {
  return { schemaVersion: 1, words };
}

test('preserves the legacy definition and appends an approved sense with explicit POS', () => {
  const entry = word('office', 'a room or building used for work');
  const result = WordSenses.mergeWords([entry], payload({
    office: {
      expected_legacy_definition: entry.definition,
      legacy_definition_pos: 'noun',
      legacy_definition_action: 'preserve',
      additional_meanings: [sense('office-position', 'a position of authority in an organization')]
    }
  }));
  assert.equal(result.applied, 1);
  assert.equal(entry.definition, 'a room or building used for work');
  assert.deepEqual(entry.meanings.map(item => item.id), ['office-legacy', 'office-position']);
  assert.equal(entry.meanings[0].partOfSpeech, 'noun');
  assert.equal(entry.meanings[0].verification, 'unverified');
  assert.equal(entry.meanings[1].verification, 'verified');
});

test('repeated merge is idempotent and does not duplicate meanings', () => {
  const entry = word('fish', 'seek indirectly');
  const data = payload({
    fish: {
      expected_legacy_definition: entry.definition,
      legacy_definition_pos: 'verb',
      legacy_definition_action: 'preserve',
      additional_meanings: [sense('fish-catch-verb', 'catch or try to catch fish', { partOfSpeech: 'verb' })]
    }
  });
  assert.equal(WordSenses.mergeWords([entry], data).applied, 1);
  const second = WordSenses.mergeWords([entry], data);
  assert.equal(second.applied, 0);
  assert.equal(second.alreadyApplied, 1);
  assert.equal(entry.meanings.length, 2);
});

test('does not treat matching IDs with changed content as already applied', () => {
  const entry = word('office', 'a room or building used for work');
  const data = payload({
    office: {
      expected_legacy_definition: entry.definition,
      legacy_definition_pos: 'noun',
      legacy_definition_action: 'preserve',
      additional_meanings: [sense('office-position', 'a position of authority')]
    }
  });
  assert.equal(WordSenses.mergeWords([entry], data).applied, 1);
  entry.meanings[1].definition = 'tampered definition';
  const second = WordSenses.mergeWords([entry], data);
  assert.equal(second.applied, 0);
  assert.equal(second.alreadyApplied, 0);
  assert.equal(second.skipped[0].reason, 'existing_meanings_mismatch');
  assert.equal(entry.meanings[1].definition, 'tampered definition');
});

test('skips a stale legacy definition without changing the word', () => {
  const entry = word('keep', 'a castle tower');
  const result = WordSenses.mergeWords([entry], payload({
    keep: {
      expected_legacy_definition: 'guard or protect',
      legacy_definition_pos: 'verb',
      legacy_definition_action: 'preserve',
      additional_meanings: [sense('keep-protect-verb', 'guard or protect', { partOfSpeech: 'verb' })]
    }
  }));
  assert.equal(result.applied, 0);
  assert.equal(result.skipped[0].reason, 'legacy_definition_mismatch');
  assert.equal(entry.definition, 'a castle tower');
  assert.equal('meanings' in entry, false);
});

test('one malformed record does not prevent another valid word from loading', () => {
  const office = word('office', 'a room or building used for work');
  const fish = word('fish', 'seek indirectly');
  const result = WordSenses.mergeWords([office, fish], payload({
    office: {
      expected_legacy_definition: office.definition,
      legacy_definition_pos: 'noun',
      legacy_definition_action: 'preserve',
      additional_meanings: [sense('office-position', 'a position of authority', { sources: ['javascript:alert(1)'] })]
    },
    fish: {
      expected_legacy_definition: fish.definition,
      legacy_definition_pos: 'verb',
      legacy_definition_action: 'preserve',
      additional_meanings: [sense('fish-catch-verb', 'catch fish', { partOfSpeech: 'verb' })]
    }
  }));
  assert.equal(result.applied, 1);
  assert.equal(result.skipped.length, 1);
  assert.equal(result.skipped[0].word, 'office');
  assert.equal('meanings' in office, false);
  assert.equal(fish.meanings.length, 2);
});

test('rejects research-only review-required meanings from production hydration', () => {
  const entry = word('fish', 'seek indirectly');
  const result = WordSenses.mergeWords([entry], payload({
    fish: {
      expected_legacy_definition: entry.definition,
      legacy_definition_pos: 'verb',
      legacy_definition_action: 'preserve',
      additional_meanings: [sense('fish-catch-verb', 'catch fish', { partOfSpeech: 'verb', verification: 'review-required' })]
    }
  }));
  assert.equal(result.applied, 0);
  assert.equal(result.skipped[0].reason, 'meaning_not_approved');
  assert.equal('meanings' in entry, false);
});

test('ignores unknown headwords instead of creating vocabulary entries', () => {
  const result = WordSenses.mergeWords([], payload({
    recreation: {
      expected_legacy_definition: 'missing',
      legacy_definition_pos: 'noun',
      legacy_definition_action: 'preserve',
      additional_meanings: [sense('recreation-leisure', 'an activity done for enjoyment')]
    }
  }));
  assert.equal(result.applied, 0);
  assert.equal(result.skipped[0].reason, 'unknown_headword');
});

test('does not replace the 14 built-in Light meanings', () => {
  const entry = word('light', 'of comparatively little physical weight or density');
  const result = WordSenses.mergeWords([entry], payload({
    light: {
      expected_legacy_definition: entry.definition,
      legacy_definition_pos: 'adjective',
      legacy_definition_action: 'preserve',
      additional_meanings: [sense('light-extra', 'a different light meaning', { partOfSpeech: 'adjective' })]
    }
  }));
  assert.equal(result.applied, 0);
  assert.equal(result.skipped[0].reason, 'built_in_light_meanings_require_migration');
  assert.equal('meanings' in entry, false);
});

test('preserves existing custom meaning arrays', () => {
  const custom = [{ id: 'custom-meaning', partOfSpeech: 'noun', definition: 'user meaning' }];
  const entry = word('office', 'a room or building used for work', custom);
  const result = WordSenses.mergeWords([entry], payload({
    office: {
      expected_legacy_definition: entry.definition,
      legacy_definition_pos: 'noun',
      legacy_definition_action: 'preserve',
      additional_meanings: [sense('office-position', 'a position of authority')]
    }
  }));
  assert.equal(result.applied, 0);
  assert.equal(result.skipped[0].reason, 'existing_meanings_preserved');
  assert.deepEqual(entry.meanings, custom);
});

test('rejects duplicate meaning IDs and invalid POS', () => {
  const a = word('office', 'a room or building used for work');
  const b = word('fish', 'seek indirectly');
  const result = WordSenses.mergeWords([a, b], payload({
    office: {
      expected_legacy_definition: a.definition,
      legacy_definition_pos: 'noun',
      legacy_definition_action: 'preserve',
      additional_meanings: [
        sense('shared-id', 'a position of authority'),
        sense('shared-id', 'a second meaning')
      ]
    },
    fish: {
      expected_legacy_definition: b.definition,
      legacy_definition_pos: 'verb',
      legacy_definition_action: 'preserve',
      additional_meanings: [sense('fish-invalid-pos', 'catch fish', { partOfSpeech: 'preposition' })]
    }
  }));
  assert.equal(result.applied, 0);
  assert.equal(result.skipped.length, 2);
  assert.equal(result.skipped[0].reason, 'duplicate_meaning_id');
  assert.equal(result.skipped[1].reason, 'invalid_part_of_speech');
});

test('rejects duplicate normalized headword keys instead of silently overwriting', () => {
  const entry = word('office', 'a room or building used for work');
  const result = WordSenses.mergeWords([entry], payload({
    office: {
      expected_legacy_definition: entry.definition,
      legacy_definition_pos: 'noun',
      legacy_definition_action: 'preserve',
      additional_meanings: [sense('office-first', 'first proposal')]
    },
    Office: {
      expected_legacy_definition: entry.definition,
      legacy_definition_pos: 'noun',
      legacy_definition_action: 'preserve',
      additional_meanings: [sense('office-second', 'second proposal')]
    }
  }));
  assert.equal(result.applied, 0);
  assert.equal(result.skipped.some(item => item.reason === 'duplicate_normalized_headword'), true);
  assert.equal('meanings' in entry, false);
});

test('rejects schema 1.1 consolidated research proposals without mutating vocabulary', () => {
  const entry = word('office', 'a room or building used for work');
  const result = WordSenses.mergeWords([entry], {
    schemaVersion: 1.1,
    words: {
      office: {
        expected_legacy_definition: entry.definition,
        legacy_definition_pos: 'noun',
        legacy_definition_action: 'preserve',
        additional_meanings: [sense('office-schema-11', 'a position of authority in an organization')]
      }
    }
  });
  assert.equal(result.applied, 0);
  assert.equal(result.skipped[0].reason, 'invalid_sense_payload');
  assert.equal('meanings' in entry, false);
});

test('rejects invalid payloads safely', () => {
  const entry = word('office', 'a room or building used for work');
  const result = WordSenses.mergeWords([entry], { schemaVersion: 2, words: {} });
  assert.equal(result.applied, 0);
  assert.equal(result.skipped[0].reason, 'invalid_sense_payload');
  assert.equal('meanings' in entry, false);
});

test('app, offline cache, and CI all include the optional sense loader and data file', () => {
  const fs = require('node:fs');
  const path = require('node:path');
  const root = path.resolve(__dirname, '..');
  const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
  const sw = fs.readFileSync(path.join(root, 'sw.js'), 'utf8');
  const workflow = fs.readFileSync(path.join(root, '.github/workflows/wordcard-tests.yml'), 'utf8');
  assert.match(html, /<script src="\.\/word-sense-loader\.js"><\/script>/);
  assert.match(html, /BokuWordSenses\.mergeWords\(words,sensePayload\)/);
  assert.match(sw, /boku-dictionary-v212/);
  assert.match(sw, /\.\/word-sense-loader\.js/);
  assert.match(sw, /\.\/word-senses\.json/);
  assert.match(workflow, /node --check word-sense-loader\.js/);
  assert.match(workflow, /word-senses\.json/);
});

/* Boku WordSense loader v1
 * Adds only explicitly approved additional meanings to exact legacy entries.
 * The legacy vocabulary tuple and definition are never modified.
 */
(function (root, factory) {
  var api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  if (root) root.BokuWordSenses = api;
}(typeof window !== 'undefined' ? window : globalThis, function () {
  'use strict';

  var ALLOWED_POS = ['adjective', 'adverb', 'noun', 'verb'];
  var ID_PATTERN = /^[a-z][a-z0-9-]*$/;

  function normalizeWord(value) {
    return String(value == null ? '' : value).trim().toLocaleLowerCase('en-US');
  }

  function isArray(value) {
    return Array.isArray(value);
  }

  function validateMeaning(meaning, usedIds) {
    if (!meaning || typeof meaning !== 'object' || Array.isArray(meaning)) return 'meaning_not_object';
    var id = String(meaning.id || '');
    if (!ID_PATTERN.test(id)) return 'invalid_meaning_id';
    if (usedIds.has(id)) return 'duplicate_meaning_id';
    if (ALLOWED_POS.indexOf(String(meaning.partOfSpeech || '').toLowerCase()) === -1) return 'invalid_part_of_speech';
    if (!String(meaning.definition || '').trim()) return 'empty_definition';
    if (!isArray(meaning.examples) || !isArray(meaning.usageNotes) || !isArray(meaning.synonyms) || !isArray(meaning.antonyms)) return 'invalid_meaning_arrays';
    if (!isArray(meaning.sources) || !meaning.sources.length) return 'missing_sources';
    if (meaning.sources.some(function (source) {
      return typeof source !== 'string' || !/^https:\/\//i.test(source);
    })) return 'invalid_source_url';
    // Research states such as review-required/pending must never become live meanings.
    if (meaning.verification !== 'verified') return 'meaning_not_approved';
    usedIds.add(id);
    return null;
  }

  function sameArray(left, right) {
    return isArray(left) && isArray(right) && left.length === right.length &&
      left.every(function (value, index) { return String(value) === String(right[index]); });
  }

  function meaningMatches(existing, expected) {
    return !!existing && typeof existing === 'object' && !Array.isArray(existing) &&
      String(existing.id || '') === expected.id &&
      String(existing.partOfSpeech || '').toLowerCase() === expected.partOfSpeech &&
      String(existing.definition || '') === expected.definition &&
      sameArray(existing.examples, expected.examples) &&
      sameArray(existing.usageNotes, expected.usageNotes) &&
      sameArray(existing.synonyms, expected.synonyms) &&
      sameArray(existing.antonyms, expected.antonyms) &&
      String(existing.verification || '') === 'verified' &&
      sameArray(existing.sources, expected.sources);
  }

  function mergeWords(words, payload) {
    var report = { applied: 0, alreadyApplied: 0, skipped: [] };
    if (!isArray(words)) {
      report.skipped.push({ word: '*', reason: 'words_not_array' });
      return report;
    }
    if (!payload || typeof payload !== 'object' || Array.isArray(payload) ||
        payload.schemaVersion !== 1 || !payload.words || typeof payload.words !== 'object' ||
        Array.isArray(payload.words)) {
      report.skipped.push({ word: '*', reason: 'invalid_sense_payload' });
      return report;
    }

    var records = new Map();
    var duplicateKeys = new Set();
    Object.keys(payload.words).forEach(function (key) {
      var normalizedKey = normalizeWord(key);
      if (!normalizedKey) {
        report.skipped.push({ word: String(key), reason: 'invalid_headword_key' });
        return;
      }
      if (records.has(normalizedKey)) {
        records.delete(normalizedKey);
        duplicateKeys.add(normalizedKey);
        return;
      }
      if (!duplicateKeys.has(normalizedKey)) records.set(normalizedKey, payload.words[key]);
    });
    duplicateKeys.forEach(function (key) {
      report.skipped.push({ word: key, reason: 'duplicate_normalized_headword' });
    });
    var usedIds = new Set();

    records.forEach(function (record, key) {
      var word = words.find(function (candidate) {
        return candidate && normalizeWord(candidate.word) === key;
      });
      if (!word) {
        report.skipped.push({ word: key, reason: 'unknown_headword' });
        return;
      }
      if (key === 'light') {
        report.skipped.push({ word: key, reason: 'built_in_light_meanings_require_migration' });
        return;
      }
      if (!record || typeof record !== 'object' || Array.isArray(record)) {
        report.skipped.push({ word: key, reason: 'invalid_word_record' });
        return;
      }
      if (String(word.definition || '') !== String(record.expected_legacy_definition || '')) {
        report.skipped.push({ word: key, reason: 'legacy_definition_mismatch' });
        return;
      }
      if (record.legacy_definition_action !== 'preserve') {
        report.skipped.push({ word: key, reason: 'legacy_definition_not_preserved' });
        return;
      }
      var legacyPos = String(record.legacy_definition_pos || '').toLowerCase();
      if (ALLOWED_POS.indexOf(legacyPos) === -1) {
        report.skipped.push({ word: key, reason: 'invalid_legacy_pos' });
        return;
      }
      if (!isArray(record.additional_meanings) || !record.additional_meanings.length) {
        report.skipped.push({ word: key, reason: 'no_additional_meanings' });
        return;
      }

      var localIds = new Set(usedIds);
      var additions = [];
      var failure = null;
      record.additional_meanings.forEach(function (meaning) {
        if (failure) return;
        failure = validateMeaning(meaning, localIds);
        if (!failure) additions.push({
          id: String(meaning.id),
          partOfSpeech: String(meaning.partOfSpeech).toLowerCase(),
          definition: String(meaning.definition),
          examples: meaning.examples.slice(),
          usageNotes: meaning.usageNotes.slice(),
          synonyms: meaning.synonyms.slice(),
          antonyms: meaning.antonyms.slice(),
          verification: 'verified',
          sources: meaning.sources.slice()
        });
      });
      if (failure) {
        report.skipped.push({ word: key, reason: failure });
        return;
      }

      var legacyId = key + '-legacy';
      if (localIds.has(legacyId)) {
        report.skipped.push({ word: key, reason: 'duplicate_legacy_meaning_id' });
        return;
      }
      if (isArray(word.meanings) && word.meanings.length) {
        var existingMeanings = word.meanings;
        var existingLegacy = existingMeanings.find(function (meaning) {
          return String(meaning && meaning.id || '') === legacyId;
        });
        var additionsPresent = additions.every(function (meaning) {
          return existingMeanings.some(function (existing) {
            return String(existing && existing.id || '') === meaning.id;
          });
        });
        if (existingLegacy && additionsPresent) {
          var legacyMatches = String(existingLegacy.partOfSpeech || '').toLowerCase() === legacyPos &&
            String(existingLegacy.definition || '') === String(word.definition) &&
            sameArray(existingLegacy.examples, []) &&
            sameArray(existingLegacy.usageNotes, []) &&
            sameArray(existingLegacy.synonyms, []) &&
            sameArray(existingLegacy.antonyms, []) &&
            String(existingLegacy.verification || '') === 'unverified' &&
            sameArray(existingLegacy.sources, []);
          var additionsMatch = additions.every(function (expected) {
            var existing = existingMeanings.find(function (meaning) {
              return String(meaning && meaning.id || '') === expected.id;
            });
            return meaningMatches(existing, expected);
          });
          if (legacyMatches && additionsMatch) {
            report.alreadyApplied++;
            additions.forEach(function (meaning) { usedIds.add(meaning.id); });
            usedIds.add(legacyId);
            return;
          }
          report.skipped.push({ word: key, reason: 'existing_meanings_mismatch' });
          return;
        }
        report.skipped.push({ word: key, reason: 'existing_meanings_preserved' });
        return;
      }

      word.meanings = [{
        id: legacyId,
        partOfSpeech: legacyPos,
        definition: String(word.definition),
        examples: [],
        usageNotes: [],
        synonyms: [],
        antonyms: [],
        verification: 'unverified',
        sources: []
      }].concat(additions);
      usedIds.add(legacyId);
      additions.forEach(function (meaning) { usedIds.add(meaning.id); });
      report.applied++;
    });

    return report;
  }

  return {
    schemaVersion: 1,
    mergeWords: mergeWords,
    normalizeWord: normalizeWord
  };
}));

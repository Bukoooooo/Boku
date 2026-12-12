/* Boku WordCard foundation v1
 * Canonical word records and the single renderer used by every vocabulary entry.
 * Legacy vocabulary is adapted at runtime; no source vocabulary is rewritten.
 */
(function (global) {
  'use strict';

  function esc(value) {
    return String(value == null ? '' : value).replace(/[&<>"']/g, function (char) {
      return ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[char]);
    });
  }

  function createRecord(word, metadata, state) {
    var meta = metadata || {};
    var source = state || {};
    var spelling = String(source.word || word || '').trim();
    var id = String(source.id || 'word-' + spelling.toLocaleLowerCase('en-US'));
    var definition = String(source.definition || '');
    var meanings = Array.isArray(source.meanings) ? source.meanings.map(function (meaning, index) {
      return {
        id: String(meaning.id || id + '-meaning-' + (index + 1)),
        definition: String(meaning.definition || ''),
        examples: Array.isArray(meaning.examples) ? meaning.examples.slice() : [],
        usageNotes: Array.isArray(meaning.usageNotes) ? meaning.usageNotes.slice() : [],
        synonyms: Array.isArray(meaning.synonyms) ? meaning.synonyms.slice() : [],
        antonyms: Array.isArray(meaning.antonyms) ? meaning.antonyms.slice() : [],
        verification: meaning.verification || 'pending',
        sources: Array.isArray(meaning.sources) ? meaning.sources.slice() : []
      };
    }) : (definition ? [{
      id: id + '-meaning-1',
      definition: definition,
      examples: [],
      usageNotes: [],
      verification: source.definitionVerification || 'unverified',
      sources: []
    }] : []);

    var chunks = Array.isArray(source.chunks) ? source.chunks.slice() : [spelling];
    var posSource = Array.isArray(meta.pos) ? meta.pos : (Array.isArray(source.pos) ? source.pos : (Array.isArray(source.partsOfSpeech) ? source.partsOfSpeech : []));
    var pos = posSource.map(function (item) { return String(item); }).filter(Boolean);
    var syllableCount = Number(meta.syllables) || null;
    var morphology = meta.morphology && typeof meta.morphology === 'object' ? meta.morphology : {};

    return {
      schemaVersion: 1,
      id: id,
      canonicalId: 'word:' + spelling.toLocaleLowerCase('en-US'),
      spelling: spelling,
      displaySpelling: spelling ? spelling.charAt(0).toLocaleUpperCase('en-US') + spelling.slice(1) : '',
      meanings: meanings,
      grammar: {
        partsOfSpeech: pos,
        verification: meta.posVerification || 'source-unrecorded'
      },
      pronunciation: {
        audioText: spelling,
        locale: meta.locale || 'en-US',
        ipa: meta.ipa || null,
        verification: meta.pronunciationVerification || 'pending'
      },
      syllables: {
        count: syllableCount,
        division: Array.isArray(meta.syllableDivision) ? meta.syllableDivision.slice() : null,
        accent: meta.syllableAccent || 'en-US',
        verification: meta.syllableVerification || (meta.syllablesEstimated ? 'estimated' : (syllableCount ? 'count-only' : 'unavailable')),
        source: meta.syllableSource || null
      },
      visualChunks: {
        items: chunks,
        editable: true,
        origin: source.custom ? 'user-word' : (source.chunkSource || 'legacy-display-chunks')
      },
      morphology: {
        baseWord: source.root || meta.root || null,
        baseWordVerification: source.rootVerification || 'unverified',
        segments: Array.isArray(morphology.segments) ? morphology.segments.slice() : [],
        likelySegments: Array.isArray(morphology.likelySegments) ? morphology.likelySegments.slice() : [],
        verification: morphology.verification || 'pending',
        sources: Array.isArray(morphology.sources) ? morphology.sources.slice() : []
      },
      relationships: {
        familyGroupIds: Array.isArray(source.familyGroupIds) ? source.familyGroupIds.slice() : []
      },
      learning: {
        favorite: Boolean(source.favorite),
        progress: source.progress || '',
        learnedStatus: source.learnedStatus || 'not-reviewed',
        difficulty: source.difficulty || null,
        attempts: Number.isFinite(source.attempts) ? source.attempts : 0,
        accuracy: Number.isFinite(source.accuracy) ? source.accuracy : null,
        lastPracticed: source.lastPracticed || null
      },
      provenance: {
        source: source.source || 'legacy-boku-data',
        migrated: true
      },
      legacy: {
        group: source.group,
        custom: Boolean(source.custom),
        pendingFamily: Boolean(source.pendingFamily)
      }
    };
  }

  function favoriteKey(word) {
    return String(word == null ? '' : word).trim().toLocaleLowerCase('en-US');
  }

  function migrateFavorites(values, words) {
    var migrated = new Set();
    (Array.isArray(values) ? values : []).forEach(function (value) {
      var raw = String(value == null ? '' : value).trim();
      if (!raw) return;
      var match = (Array.isArray(words) ? words : []).filter(Boolean).find(function (word) {
        return String(word.id) === raw || favoriteKey(word.word) === favoriteKey(raw);
      });
      if (match) migrated.add(favoriteKey(match.word));
      else if (/^[a-z][a-z'-]*$/i.test(raw)) migrated.add(favoriteKey(raw));
    });
    return migrated;
  }

  function toggleFavorite(favorites, word) {
    var key = favoriteKey(word);
    if (!key) return false;
    if (favorites.has(key)) favorites.delete(key);
    else favorites.add(key);
    return favorites.has(key);
  }

  function verifiedSegments(record) {
    return validSegments(record, record.morphology.segments, 'verified');
  }

  function likelySegments(record) {
    return validSegments(record, record.morphology.likelySegments, 'likely');
  }

  function validSegments(record, source, verification) {
    var spelling = record.spelling.toLocaleLowerCase('en-US');
    return (Array.isArray(source) ? source : []).filter(function (segment) {
      if (!segment || segment.verification !== verification) return false;
      var start = Number(segment.start);
      var end = Number(segment.end);
      var text = String(segment.text || '');
      return Number.isInteger(start) && Number.isInteger(end) &&
        start >= 0 && end > start && end <= spelling.length &&
        spelling.slice(start, end) === text.toLocaleLowerCase('en-US') &&
        (segment.type === 'prefix' || segment.type === 'suffix');
    });
  }

  function displaySegments(record) {
    var verified = verifiedSegments(record);
    var candidates = likelySegments(record);
    return verified.concat(candidates.filter(function (candidate) {
      return !verified.some(function (part) {
        return candidate.start < part.end && candidate.end > part.start;
      });
    })).sort(function (a, b) { return a.start - b.start; });
  }

  function render(record, options) {
    var opts = options || {};
    var spelling = record.displaySpelling;
    var parts = displaySegments(record);
    var showParts = Boolean(opts.showParts && parts.length);
    var wordHtml = esc(spelling);

    if (showParts) {
      var cursor = 0;
      var pieces = [];
      parts.slice().sort(function (a, b) { return a.start - b.start; }).forEach(function (part) {
        if (part.start < cursor) return;
        pieces.push(esc(spelling.slice(cursor, part.start)));
        pieces.push('<span class="word-part-' + part.type + '" data-part-audio="' + esc(part.text) + '" title="' + (part.verification === 'verified' ? 'Verified ' : 'Likely ') + part.type + ': ' + esc(part.text) + '">' + esc(spelling.slice(part.start, part.end)) + '</span>');
        cursor = part.end;
      });
      pieces.push(esc(spelling.slice(cursor)));
      wordHtml = pieces.join('');
    }

    var pos = (Array.isArray(record.grammar.partsOfSpeech) ? record.grammar.partsOfSpeech : []).map(function (item) {
      return '<span class="pos" aria-label="Part of speech">' + esc(String(item).charAt(0).toUpperCase() + String(item).slice(1)) + '</span>';
    }).join(' · ');
    var syllable = record.syllables.count
      ? '<span class="syllable-count">' + (record.syllables.verification === 'estimated' ? '~' : '') + esc(record.syllables.count) + ' ' + (record.syllables.count === 1 ? 'syllable' : 'syllables') + '</span>'
      : '';
    var meanings = record.meanings.map(function (meaning) {
      return meaning.definition ? '<p class="definition">' + esc(meaning.definition) + '</p>' : '';
    }).join('');
    var chunks = record.visualChunks.items.map(esc).join(' – ');
    var family = opts.familyHtml || '';
    var groupLabel = record.legacy.pendingFamily ? 'Family word · details pending' : (record.legacy.custom ? 'Your word' : 'Group ' + esc(record.legacy.group));
    var partControl = '<span class="part-toggle" role="button" tabindex="0" data-parts-toggle="' + esc(record.id) + '" aria-label="Toggle likely prefix and suffix highlighting" aria-pressed="' + String(showParts) + '" title="' + (parts.length ? 'Toggle likely prefix and suffix highlighting' : 'No likely prefix or suffix detected yet') + '">P/S</span>';

    var pendingNotice = record.legacy.pendingFamily ? '<p class="word-pending-note">This word is connected to the family, but its vocabulary entry has not been added or verified yet.</p>' : '';
    var chunkEdit = record.legacy.pendingFamily ? '<button class="chunk-edit" type="button" disabled title="Chunk editing is unavailable until this word has a vocabulary record">✎</button>' : '<button class="chunk-edit" data-edit="' + esc(record.id) + '" title="Edit visual spelling chunks" aria-label="Edit chunks for ' + esc(spelling) + '">✎</button>';

    return '<article class="word-card" data-id="' + esc(record.id) + '" data-word-card-version="1">' +
      '<div class="word-head"><button class="word-open" type="button" data-open-word="' + esc(record.spelling) + '" aria-label="Open ' + esc(spelling) + ' as the active WordCard"><span class="word">' + wordHtml + '</span></button>' +
      '<button class="word-listen" type="button" data-audio="' + esc(record.id) + '" title="Listen to this word" aria-label="Listen to ' + esc(spelling) + '"><img src="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAEAAAABACAYAAACqaXHeAAADo0lEQVR42u2bPagcdRTFf2d2xA9SaCNIVCzT2QjiB0RJGrFQ0BTaKFgoIoIWNqJYWKiNBoJIIGhIIfgqwcJGtFJT2KSxsdBXiB8ISkDUzMyxyB1yWZ/v7c7u2zc7Oxf+/IfZ2Zk5Z869/88La2y2J+n4Odvbtivbv9p+Oc4XtsXQzHYZ9SHb7/uKNen4tWmihgBcCfztti8E2CqBr6Ncsn24/d8QwBfp+EnbFwPwJf/X6qiPDkIF6atfbftUAlp5Z6tDEbsSUK6D5IGJpMr2EeAD4E6gBgpgty+7p+yLdZB8gD8BfBngqwC+sF8XfZa8pAaQ7beAj4Ab4ssvTbllj8FXtm8BzgL3zyj59VZANHFFgH8QOB/glyb53hJgeyLJkhrbrwKfADctW/K9dIEk+RuB08BDQBM/72v7XR605IFW8kejibstJL+Sdyt6IPna9gvAZ6sGf2AKSJK/HngXeAxwyH6l71R2kOzcJsn5HgH+DuAccCRF+ZUrspxVroCjY7Joz66w/RTwDnDNqiU/NwHRLteZiA7tcRPBrrZ9D/BeOn+ggbicAXxj+1HgGeDWWQcZ7S3i2kckXYhz1wZw73cTtxABEaVr288DJxd8znXTakjtfP8IiEBV274ZeCNetukQpFoF9ALsPAqYRHC6KyTbtTvaJV6s1Pb6ogoQg7VZJK1NJ4CRgJGAkYCRgJGAkYCRgJGAkYCRgJGAkYCRgJGAkYCRgE0jYKOnxHo/qbmo/d9Mbx31eeCfuK6i27R4sXYKkORYGNkGXorryqjnKe22Fq2bAoiFkULSSds/As8Ch9ufZ7z/VcChUFEmvelLbNl1sSPWBQtJW8BWh8XRkssrwBfbpTbgz6S85qBdZM+HBwmTdpVYUhP1LOVvSX+0/4nl8a+Ap4G/4vlV7/sBLfDYxjZ3yWQCjaTTwL3AtynAurcE5ODYpewQYEtJ3wB3Ax8mV2x6TcCyLLbITCT9Lulx4MXUZFaDJyC1Mgoi3gaOA98nlxj+WCBtkyslfc7lneAfBwnNKlyiF7205BK/SHoYeCV1puqNGA0mlygkvQ48APzElc0awx8Op83SpaRPwyW+SC7hQROwg0tsA8eAN+Ndtd8u0SvLSY+2T9j+bZcssU5ZY70eqrY7U8MltsIlvg6XqJfhEr2fEou4UAUJ3wH3AafSULvemNmsqcTJJzYqcTIBnyd1thpU6uwUETl5+szGJE9PkTCdPv9DfPWfZ02f/xeyLkAKP/9kXwAAAABJRU5ErkJggg==" alt="" aria-hidden="true"></button>' +
      '<span class="tag">' + groupLabel + '</span>' +
      '<button class="collection-add" type="button" data-collection-add="' + esc(record.spelling) + '" title="Add to a study collection" aria-label="Add ' + esc(record.spelling) + ' to a study collection">＋ List</button>' +
      '<button class="star ' + (record.learning.favorite ? 'on' : '') + '" data-fav="' + esc(record.id) + '" title="' + (record.learning.favorite ? 'Remove from favorites' : 'Add to favorites') + '" aria-label="' + (record.learning.favorite ? 'Remove from favorites' : 'Add to favorites') + '" aria-pressed="' + String(record.learning.favorite) + '">' + (record.learning.favorite ? '★' : '☆') + '</button></div>' +
      '<div class="word-meta">' + pos + syllable + partControl + '</div>' +
      pendingNotice +
      '<div class="chunks-row"><div class="chunks">' + chunks + '</div>' + chunkEdit + '</div>' +
      meanings +
      '<div class="answer-row"><div class="answer-input-wrap"><input type="text" data-answer="' + esc(record.id) + '" placeholder="Type the word here..." autocomplete="off" autocorrect="off" autocapitalize="off" spellcheck="false"><button type="button" class="primary answer-check" data-check="' + esc(record.id) + '" title="Check spelling" aria-label="Check spelling">Check</button></div></div>' +
      '<div class="feedback" data-feedback="' + esc(record.id) + '">' + esc(record.learning.progress) + '</div>' +
      family +
      '</article>';
  }

  global.BokuWordCard = Object.freeze({
    schemaVersion: 1,
    createRecord: createRecord,
    render: render,
    verifiedSegments: verifiedSegments,
    likelySegments: likelySegments,
    displaySegments: displaySegments,
    favoriteKey: favoriteKey,
    migrateFavorites: migrateFavorites,
    toggleFavorite: toggleFavorite
  });
})(window);

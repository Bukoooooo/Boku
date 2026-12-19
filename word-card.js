/* Boku WordCard foundation v1
 * Canonical word records and the single renderer used by every vocabulary entry.
 * Legacy vocabulary is adapted at runtime; no source vocabulary is rewritten.
 */
(function (global) {
  'use strict';
  if (typeof document !== 'undefined') {
  var familyTreeStyles = document.createElement('style');
  familyTreeStyles.textContent = [
    '.word-card .family-tree-toggle{width:100%;margin:14px 0 0;padding-top:10px;border-top:1px solid var(--line);}',
    '.word-card .family-tree-toggle>summary{display:inline-flex;align-items:center;gap:7px;min-height:32px;padding:5px 10px;border:1px solid var(--line);border-radius:8px;background:var(--panel2);color:var(--accent);font-size:12px;font-weight:700;cursor:pointer;list-style:none;user-select:none;}',
    '.word-card .family-tree-toggle>summary::-webkit-details-marker{display:none;}',
    '.word-card .family-tree-toggle>summary:before{content:"＋";font-size:14px;line-height:1;}',
    '.word-card .family-tree-toggle[open]>summary:before{content:"−";}',
    '.word-card .family-tree-hide{display:none;}',
    '.word-card .family-tree-toggle[open] .family-tree-show{display:none;}',
    '.word-card .family-tree-toggle[open] .family-tree-hide{display:inline;}',
    '.word-card .family-tree-content{padding-top:5px;}',
    '.word-card .family-tree-content .word-family{margin:0;padding-top:8px;justify-content:flex-start;text-align:left;gap:8px;}',
    '@media(max-width:600px){.word-card .family-tree-toggle{margin-top:12px;padding-top:9px}.word-card .family-tree-toggle>summary{min-height:36px;padding:7px 11px}.word-card .family-tree-content .word-family{justify-content:flex-start;gap:7px;font-size:13px;}}'
  ].join('');
  document.head.appendChild(familyTreeStyles);
  var posTabStyles = document.createElement('style');
  posTabStyles.textContent = [
    '.word-meta .word-pos-tabs{display:flex;flex-wrap:wrap;align-items:center;gap:12px;}',
    '.word-meta .word-pos-tab{appearance:none;border:0;padding:0;background:transparent;color:var(--text);font:inherit;font-size:12px;font-weight:600;line-height:1.4;cursor:pointer;text-decoration:none;}',
    '.word-card .word-meta{position:relative;z-index:20;isolation:isolate;pointer-events:auto!important;}',
    '.word-card .word-meta .word-pos-tab{pointer-events:auto!important;position:relative;z-index:21;touch-action:manipulation;-webkit-tap-highlight-color:transparent;}',
    '.word-meta .word-pos-tab:hover,.word-meta .word-pos-tab:focus-visible{text-decoration:underline;text-underline-offset:3px;}',
    '.word-meta .word-pos-tab.is-active{color:var(--accent);font-weight:750;text-decoration:underline;text-underline-offset:3px;}',
    '.word-card .word-meanings-more{margin-top:7px;}',
    '.word-card .word-meanings-more>summary{display:inline;color:var(--muted);font-size:12px;cursor:pointer;list-style:none;}',
    '.word-card .word-meanings-more>summary::-webkit-details-marker{display:none;}',
    '.word-card .word-meanings-more>summary:hover{text-decoration:underline;text-underline-offset:3px;}',
    '.word-card .word-meanings-more .word-meaning{margin-top:9px;}',
    '.word-card .word-meaning-group[hidden],.word-card .word-meaning[hidden]{display:none!important;}'
  ].join('');
  document.head.appendChild(posTabStyles);
  }


  var LIGHT_MEANINGS = [
    ['noun','The natural or artificial energy that makes things visible and allows the eyes to see.','The morning light filled the room.'],
    ['noun','The brightness or illumination that comes from a source such as the sun, a lamp, or a candle.','There was not enough light to read.'],
    ['noun','A device that produces light, such as a lamp, bulb, or traffic signal.','Please turn off the kitchen light.'],
    ['noun','A way of seeing, understanding, or explaining a person, event, or situation.','The new evidence put the problem in a different light.'],
    ['noun','A source of understanding, knowledge, or guidance.','Education can bring light to difficult questions.'],
    ['verb','To provide light to a place or object so that it can be seen.','The street lamps light the road at night.'],
    ['verb','To cause something to start burning; to set something on fire.','She used a match to light the candle.'],
    ['verb','To become bright or begin to shine.','The sky began to light as the sun rose.'],
    ['adjective','Weighing comparatively little; not heavy.','This bag is light enough to carry easily.'],
    ['adjective','Having a pale colour or a low degree of darkness.','She wore a light blue shirt.'],
    ['adjective','Filled with or receiving a good amount of light; bright.','We chose a light room with large windows.'],
    ['adjective','Small in amount, degree, or intensity.','There was a light rain during the afternoon.'],
    ['adjective','Not difficult, serious, or demanding; requiring little effort.','They had a light day at work.'],
    ['adjective','Moving easily and gracefully; not heavy or awkward in movement.','The dancer had a light step.'],
    ['adverb','With little weight or baggage; carrying only a small amount.','For the short trip, we decided to travel light.']
  ].map(function (item, index) {
    return {id:'light-meaning-'+(index+1),partOfSpeech:item[0],definition:item[1],examples:[item[2]],verification:'review-required',sources:[]};
  });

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
        partOfSpeech: String(meaning.partOfSpeech || meaning.pos || '').toLowerCase(),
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
      partOfSpeech: String(source.definitionPartOfSpeech || '').toLowerCase(),
      definition: definition,
      examples: [],
      usageNotes: [],
      verification: source.definitionVerification || 'unverified',
      sources: []
    }] : []);

    if ((!Array.isArray(source.meanings) || source.meanings.length === 0) && spelling.toLocaleLowerCase('en-US') === 'light') {
      meanings = LIGHT_MEANINGS.map(function (meaning) {
        return {id:meaning.id,partOfSpeech:meaning.partOfSpeech,definition:meaning.definition,examples:meaning.examples.slice(),usageNotes:[],synonyms:[],antonyms:[],verification:meaning.verification,sources:[]};
      });
    }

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
      legacyDefinition: definition,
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


  function icon(name) {
    var paths = { sound: '<path d="M11 5 6 9H3v6h3l5 4V5Z"/><path d="M15.5 8.5a5 5 0 0 1 0 7"/><path d="M19 5a10 10 0 0 1 0 14"/>', add: '<path d="M12 5v14M5 12h14"/>', heart: '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1.1-1.1a5.5 5.5 0 0 0-7.8 7.8l1.1 1.1L12 21l7.8-7.5 1.1-1.1a5.5 5.5 0 0 0-.1-7.8Z"/>', heartFilled: '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1.1-1.1a5.5 5.5 0 0 0-7.8 7.8l1.1 1.1L12 21l7.8-7.5 1.1-1.1a5.5 5.5 0 0 0-.1-7.8Z" fill="currentColor" stroke="currentColor"/>', edit: '<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L8 18l-4 1 1-4Z"/>', morphology: '<path d="M4 7h16M4 12h10M4 17h16"/><path d="m16 10 3 2-3 2"/>', check: '<path d="m5 12 4 4L19 6"/>' };
    return '<svg class="word-icon" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">' + (paths[name] || '') + '</svg>';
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

    var meaningPos = [];
    record.meanings.forEach(function (meaning) {
      var value = String(meaning.partOfSpeech || '').toLowerCase();
      if (value && meaningPos.indexOf(value) === -1) meaningPos.push(value);
    });
    var preferredPosOrder = ['adjective', 'adverb', 'noun', 'verb'];
    var availablePos = preferredPosOrder.filter(function (item) { return meaningPos.indexOf(item) !== -1; });
    meaningPos.forEach(function (item) { if (availablePos.indexOf(item) === -1) availablePos.push(item); });
    if (!availablePos.length && Array.isArray(record.grammar.partsOfSpeech)) {
      availablePos = record.grammar.partsOfSpeech.map(function (item) { return String(item).toLowerCase(); });
    }
    var activePos = availablePos.length ? availablePos[0] : '';
    var pos = meaningPos.length
      ? '<div class="word-pos-tabs" role="group" aria-label="Highlight meanings by part of speech">' + availablePos.map(function (item, index) {
          var label = String(item).charAt(0).toUpperCase() + String(item).slice(1);
          var groupId = record.id + '-meanings-' + item;
          return '<span class="pos word-pos-tab' + (index === 0 ? ' is-active' : '') + '" role="button" tabindex="0" data-pos-select="' + esc(item) + '" aria-controls="' + esc(groupId) + '" aria-pressed="' + String(index === 0) + '">' + esc(label) + '</span>';
        }).join('') + '</div>'
      : availablePos.map(function (item) {
          return '<span class="pos" aria-label="Part of speech">' + esc(String(item).charAt(0).toUpperCase() + String(item).slice(1)) + '</span>';
        }).join(' · ');
    var syllable = record.syllables.count
      ? '<span class="syllable-count">' + (record.syllables.verification === 'estimated' ? '~' : '') + esc(record.syllables.count) + ' ' + (record.syllables.count === 1 ? 'syllable' : 'syllables') + '</span>'
      : '';
    var definitionPreviewLimit = Number(opts.definitionPreviewLimit) || 0;
    var legacyDefinition = String(record.legacyDefinition || '');
    var meanings = availablePos.map(function (posValue) {
      var group = record.meanings.filter(function (meaning) {
        return String(meaning.partOfSpeech || '').toLowerCase() === posValue;
      });
      if (!group.length) return '';
      var label = posValue.charAt(0).toUpperCase() + posValue.slice(1);
      var renderedGroup = group.map(function (meaning) {
        if (!meaning.definition) return '';
        var fullDefinition = String(meaning.definition);
        var definitionText = fullDefinition;
        var truncated = definitionPreviewLimit > 0 && fullDefinition.length > definitionPreviewLimit;
        if (truncated) {
          var preview = fullDefinition.slice(0, definitionPreviewLimit);
          var lastSpace = preview.lastIndexOf(' ');
          if (lastSpace > Math.floor(definitionPreviewLimit * 0.65)) preview = preview.slice(0, lastSpace);
          definitionText = preview.trimEnd() + '...';
        }
        var meaningId = String(meaning.id || '');
        var exampleHtml = (meaning.examples || []).map(function (example) {
          return '<p class="word-meaning-example">' + esc(example) + '</p>';
        }).join('');
        return '<div class="word-meaning" data-meaning-pos="' + esc(posValue) + '" data-meaning-id="' + esc(meaningId) + '"><p class="definition"' + (truncated ? ' data-definition-truncated="true" title="' + esc(fullDefinition) + '"' : '') + '>' + esc(definitionText) + '</p>' + exampleHtml + '</div>';
      }).join('');
      var visibleMeaningCount = 2;
      var groupHtml = renderedGroup;
      if (group.length > visibleMeaningCount) {
        var firstMeanings = group.slice(0, visibleMeaningCount);
        var firstHtml = firstMeanings.map(function (meaning) {
          var fullDefinition = String(meaning.definition || '');
          var exampleHtml = (meaning.examples || []).map(function (example) {
            return '<p class="word-meaning-example">' + esc(example) + '</p>';
          }).join('');
          return '<div class="word-meaning" data-meaning-pos="' + esc(posValue) + '" data-meaning-id="' + esc(meaning.id || '') + '"><p class="definition">' + esc(fullDefinition) + '</p>' + exampleHtml + '</div>';
        }).join('');
        var moreHtml = group.slice(visibleMeaningCount).map(function (meaning) {
          var exampleHtml = (meaning.examples || []).map(function (example) {
            return '<p class="word-meaning-example">' + esc(example) + '</p>';
          }).join('');
          return '<div class="word-meaning" data-meaning-pos="' + esc(posValue) + '" data-meaning-id="' + esc(meaning.id || '') + '"><p class="definition">' + esc(meaning.definition || '') + '</p>' + exampleHtml + '</div>';
        }).join('');
        groupHtml = firstHtml + '<details class="word-meanings-more"><summary>Show ' + (group.length - visibleMeaningCount) + ' more meanings</summary>' + moreHtml + '</details>';
      }
      var legacyHtml = posValue === 'adjective' && legacyDefinition
        ? '<div class="legacy-definition-preserved"><span class="legacy-definition-label">Original Boku definition (preserved)</span><p class="definition">' + esc(legacyDefinition) + '</p></div>'
        : '';
      return '<section id="' + esc(record.id + '-meanings-' + posValue) + '" class="word-meaning-group' + (posValue === activePos ? ' is-selected' : '') + '" data-pos-group="' + esc(posValue) + '"' + (posValue === activePos ? '' : ' hidden') + '><h3 class="word-meaning-group-title">' + esc(label) + '</h3>' + legacyHtml + '<div class="word-meaning-list">' + groupHtml + '</div></section>';
    }).join('');
    var unclassifiedMeanings = record.meanings.filter(function (meaning) {
      return !String(meaning.partOfSpeech || '').trim();
    });
    var unclassifiedHtml = unclassifiedMeanings.map(function (meaning) {
      if (!meaning.definition) return '';
      var fullDefinition = String(meaning.definition);
      var definitionText = fullDefinition;
      var truncated = definitionPreviewLimit > 0 && fullDefinition.length > definitionPreviewLimit;
      if (truncated) {
        var preview = fullDefinition.slice(0, definitionPreviewLimit);
        var lastSpace = preview.lastIndexOf(' ');
        if (lastSpace > Math.floor(definitionPreviewLimit * 0.65)) preview = preview.slice(0, lastSpace);
        definitionText = preview.trimEnd() + '...';
      }
      return '<div class="word-meaning" data-meaning-pos="" data-meaning-id="' + esc(meaning.id || '') + '"><p class="definition"' + (truncated ? ' data-definition-truncated="true" title="' + esc(fullDefinition) + '"' : '') + '>' + esc(definitionText) + '</p></div>';
    }).join('');
    if (unclassifiedHtml) {
      meanings += '<div class="word-meaning-list word-meaning-list-unclassified">' + unclassifiedHtml + '</div>';
    }
    var chunks = record.visualChunks.items.map(esc).join(' – ');
    var family = opts.familyHtml ? '<details class="family-tree-toggle"><summary><span class="family-tree-show">Show family tree</span><span class="family-tree-hide">Hide family tree</span></summary><div class="family-tree-content">' + opts.familyHtml + '</div></details>' : '';
    var partControl = '<span class="part-toggle" role="button" tabindex="0" data-parts-toggle="' + esc(record.id) + '" aria-label="Toggle likely prefix and suffix highlighting" aria-pressed="' + String(showParts) + '" title="' + (parts.length ? 'Toggle prefix and suffix highlighting' : 'No likely prefix or suffix detected yet') + '">P/S</span>';

    var pendingNotice = record.legacy.pendingFamily ? '<p class="word-pending-note">This word is connected to the family, but its vocabulary entry has not been added or verified yet.</p>' : '';
    var chunkEdit = record.legacy.pendingFamily ? '<button class="chunk-edit word-icon-button" type="button" disabled aria-label="Edit chunks unavailable" title="Chunk editing is unavailable until this word has a vocabulary record">' + icon('edit') + '</button>' : '<button class="chunk-edit word-icon-button" data-edit="' + esc(record.id) + '" title="Edit visual spelling chunks" aria-label="Edit chunks for ' + esc(spelling) + '">' + icon('edit') + '</button>';

    return '<article class="word-card" data-id="' + esc(record.id) + '" data-word-card-version="1">' +
      '<div class="word-head"><button class="word-open" type="button" data-open-word="' + esc(record.spelling) + '" aria-label="Open ' + esc(spelling) + ' as the active WordCard"><span class="word">' + wordHtml + '</span></button>' +
      '<button class="word-listen word-icon-button" type="button" data-audio="' + esc(spelling) + '" title="Listen to this word" aria-label="Listen to ' + esc(spelling) + '">' + icon('sound') + '</button>' +
      '<button class="collection-add word-icon-button" type="button" data-collection-add="' + esc(record.spelling) + '" title="Add to a study collection" aria-label="Add ' + esc(record.spelling) + ' to a study collection">' + icon('add') + '</button>' +
      '<button class="star word-icon-button ' + (record.learning.favorite ? 'on' : '') + '" data-fav="' + esc(record.id) + '" title="' + (record.learning.favorite ? 'Remove from favorites' : 'Add to favorites') + '" aria-label="' + (record.learning.favorite ? 'Remove from favorites' : 'Add to favorites') + '" aria-pressed="' + String(record.learning.favorite) + '">' + (record.learning.favorite ? '★' : '☆') + '</button></div>' +
      '<div class="word-meta">' + pos + syllable + partControl + '</div>' +
      pendingNotice +
      '<div class="chunks-row"><div class="chunks">' + chunks + '</div>' + chunkEdit + '</div>' +
      meanings +
      '<div class="answer-row"><div class="answer-input-wrap"><input type="text" data-answer="' + esc(record.id) + '" placeholder="Type the word here..." autocomplete="off" autocorrect="off" autocapitalize="off" spellcheck="false"><button type="button" class="primary answer-check" data-check="' + esc(record.id) + '" title="Check spelling" aria-label="Check spelling"><span class="visually-hidden">Check</span>' + icon('check') + '</button></div></div>' +
      '<div class="feedback" data-feedback="' + esc(record.id) + '">' + esc(record.learning.progress) + '</div>' +
      family +
      '</article>';
  }

  if (typeof document !== 'undefined') {
    document.addEventListener('keydown', function (event) {
      var tab = event.target && event.target.closest ? event.target.closest('[data-pos-select]') : null;
      if (!tab || (event.key !== 'Enter' && event.key !== ' ')) return;
      event.preventDefault();
      tab.click();
    });
    document.addEventListener('click', function (event) {
      var tab = event.target && event.target.closest ? event.target.closest('[data-pos-select]') : null;
      if (!tab) return;
      var card = tab.closest('.word-card');
      if (!card) return;
      var selected = String(tab.getAttribute('data-pos-select') || '').toLowerCase();
      card.querySelectorAll('[data-pos-select]').forEach(function (button) {
        var active = String(button.getAttribute('data-pos-select') || '').toLowerCase() === selected;
        button.classList.toggle('is-active', active);
        button.setAttribute('aria-pressed', String(active));
      });
      card.querySelectorAll('[data-pos-group]').forEach(function (group) {
        var active = String(group.getAttribute('data-pos-group') || '').toLowerCase() === selected;
        group.classList.toggle('is-selected', active);
        group.hidden = !active;
      });
    }, true);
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

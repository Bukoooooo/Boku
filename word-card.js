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
    '.word-card .word-meaning-group[hidden],.word-card .word-meaning[hidden]{display:none!important;}',
    '.word-card .word-pos-pending{color:var(--muted);cursor:default;}',
    '.word-card .word-meaning-group{scroll-margin-top:16px;}',
    '.word-card .word-meaning-usage-note{margin:5px 0;color:var(--muted);font-size:12px;line-height:1.45;}',
    '.word-card .word-grammar-usages{display:flex;flex-direction:column;gap:4px;margin-top:6px;}',
    '.word-card .word-grammar-usage{display:flex;flex-wrap:wrap;gap:6px;font-size:12px;color:var(--muted);}',
    '.word-card .word-inflection-forms{margin-top:12px;padding-top:10px;border-top:1px solid var(--border);}',
    '.word-card .word-inflection-forms ul{margin:6px 0 0;padding-left:18px;}',
    '.word-card .word-inflection-form{margin:3px 0;}',
    '.word-card .word-inflection-feature,.word-card .word-inflection-base{color:var(--muted);font-size:12px;}'
  ].join('');
  document.head.appendChild(posTabStyles);
  }


  var LIGHT_MEANINGS = [
    {id:'light-meaning-1',partOfSpeech:'noun',definition:'The natural or artificial energy that makes things visible and allows the eyes to see.',examples:[],usageNotes:[],synonyms:[],antonyms:[],verification:'review-required',sources:[],sourceIds:[]},
    {id:'light-meaning-2',partOfSpeech:'noun',definition:'The brightness or illumination that comes from a source such as the sun, a lamp, or a candle.',examples:[],usageNotes:[],synonyms:[],antonyms:[],verification:'review-required',sources:[],sourceIds:[]},
    {id:'light-meaning-3',partOfSpeech:'noun',definition:'A device that produces light, such as a lamp, bulb, or traffic signal.',examples:[],usageNotes:[],synonyms:[],antonyms:[],verification:'review-required',sources:[],sourceIds:[]},
    {id:'light-meaning-4',partOfSpeech:'noun',definition:'A way of seeing, understanding, or explaining a person, event, or situation.',examples:[],usageNotes:[],synonyms:[],antonyms:[],verification:'review-required',sources:[],sourceIds:[]},
    {id:'light-meaning-5',partOfSpeech:'noun',definition:'A source of understanding, knowledge, or guidance.',examples:[],usageNotes:[],synonyms:[],antonyms:[],verification:'review-required',sources:[],sourceIds:[]},
    {id:'light-meaning-6',partOfSpeech:'verb',definition:'To provide light to a place or object so that it can be seen.',examples:[],usageNotes:[],synonyms:[],antonyms:[],verification:'review-required',sources:[],sourceIds:[]},
    {id:'light-meaning-7',partOfSpeech:'verb',definition:'To become illuminated, especially when a lamp or other device is switched on.',examples:[],usageNotes:[],synonyms:[],antonyms:[],verification:'review-required',sources:[],sourceIds:[]},
    {id:'light-meaning-8',partOfSpeech:'adjective',definition:'of comparatively little physical weight or density',examples:[],usageNotes:[],synonyms:[],antonyms:[],verification:'review-required',sources:[],sourceIds:[]},
    {id:'light-meaning-9',partOfSpeech:'adjective',definition:'Having a pale colour or a low degree of darkness.',examples:[],usageNotes:[],synonyms:[],antonyms:[],verification:'review-required',sources:[],sourceIds:[]},
    {id:'light-meaning-10',partOfSpeech:'adjective',definition:'Filled with or receiving a good amount of light; bright.',examples:[],usageNotes:[],synonyms:[],antonyms:[],verification:'review-required',sources:[],sourceIds:[]},
    {id:'light-meaning-11',partOfSpeech:'adjective',definition:'Small in amount, degree, or intensity.',examples:[],usageNotes:[],synonyms:[],antonyms:[],verification:'review-required',sources:[],sourceIds:[]},
    {id:'light-meaning-12',partOfSpeech:'adjective',definition:'Not difficult, serious, or demanding; requiring little effort.',examples:[],usageNotes:[],synonyms:[],antonyms:[],verification:'review-required',sources:[],sourceIds:[]},
    {id:'light-meaning-13',partOfSpeech:'adjective',definition:'Moving easily and gracefully; not heavy or awkward in movement.',examples:[],usageNotes:[],synonyms:[],antonyms:[],verification:'review-required',sources:[],sourceIds:[]},
    {id:'light-meaning-14',partOfSpeech:'adverb',definition:'With little weight or baggage; carrying only a small amount.',examples:[],usageNotes:[],synonyms:[],antonyms:[],verification:'review-required',sources:[],sourceIds:[]},
    {id:'light-meaning-15',partOfSpeech:'verb',definition:'To start a fire or cause something to begin burning.',examples:['He used a match to light the paper.','The logs took several tries to light.'],usageNotes:['Transitive: light a candle, fire, or stove.','Intransitive: something begins to burn.','The past tense and past participle are usually lit; lighted is also used.'],synonyms:['ignite'],antonyms:[],verification:'review-required',sources:[],sourceIds:[]}
  ];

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
        sources: Array.isArray(meaning.sources) ? meaning.sources.slice() : [],
        sourceIds: Array.isArray(meaning.sourceIds) ? meaning.sourceIds.map(String) : [],
        senseMappings: (Array.isArray(meaning.senseMappings) ? meaning.senseMappings : (meaning.senseKey ? [{senseKey:meaning.senseKey,mappingStatus:'unresolved',sourceIds:[],note:'Migrated from legacy singular senseKey'}] : [])).filter(function (mapping) {
          return mapping && String(mapping.senseKey || '').trim();
        }).map(function (mapping) {
          return {
            senseKey: String(mapping.senseKey),
            mappingStatus: String(mapping.mappingStatus || 'unresolved'),
            sourceIds: Array.isArray(mapping.sourceIds) ? mapping.sourceIds.map(String) : [],
            note: String(mapping.note || '')
          };
        })
      };
    }) : (definition ? [{
      id: id + '-meaning-1',
      partOfSpeech: String(source.definitionPartOfSpeech || '').toLowerCase(),
      definition: definition,
      examples: [],
      usageNotes: [],
      verification: source.definitionVerification || 'unverified',
      sources: [],
      sourceIds: []
    }] : []);

    if ((!Array.isArray(source.meanings) || source.meanings.length === 0) && spelling.toLocaleLowerCase('en-US') === 'light') {
      meanings = LIGHT_MEANINGS.map(function (meaning) {
        return {id:meaning.id,partOfSpeech:meaning.partOfSpeech,definition:meaning.definition,examples:meaning.examples.slice(),usageNotes:meaning.usageNotes.slice(),synonyms:meaning.synonyms.slice(),antonyms:meaning.antonyms.slice(),verification:meaning.verification,sources:meaning.sources.slice(),sourceIds:meaning.sourceIds.slice()};
      });
    }

    var chunks = Array.isArray(source.chunks) && source.chunks.length ? source.chunks.slice() : [spelling];
    var grammarMeta = meta.grammar && typeof meta.grammar === 'object' ? meta.grammar : {};
    var posSource = Array.isArray(meta.pos) ? meta.pos : (Array.isArray(grammarMeta.partsOfSpeech) ? grammarMeta.partsOfSpeech : (Array.isArray(source.pos) ? source.pos : (Array.isArray(source.partsOfSpeech) ? source.partsOfSpeech : [])));
    var pos = posSource.map(function (item) { return String(item); }).filter(Boolean);
    var usageSource = Array.isArray(grammarMeta.usages) ? grammarMeta.usages : (Array.isArray(meta.usages) ? meta.usages : (Array.isArray(source.usages) ? source.usages : []));
    var grammarUsages = usageSource.map(function (usage, index) {
      var item = typeof usage === 'string' ? {construction:usage} : (usage || {});
      return {id:String(item.id || 'usage-' + (index + 1)),partOfSpeech:String(item.partOfSpeech || item.pos || '').toLowerCase(),subtype:String(item.subtype || ''),construction:String(item.construction || ''),example:String(item.example || ''),scope:String(item.scope || ''),register:String(item.register || ''),sourceIds:Array.isArray(item.sourceIds) ? item.sourceIds.slice() : []};
    });
    var taxonomySource = grammarMeta.taxonomy || meta.posTaxonomy || source.posTaxonomy || {};
    var relationshipSource = source.relationships && typeof source.relationships === 'object' ? source.relationships : {};
    var metadataRelationships = meta.relationships && typeof meta.relationships === 'object' ? meta.relationships : {};
    var familyGroupIds = Array.isArray(source.familyGroupIds) ? source.familyGroupIds.slice() : (Array.isArray(relationshipSource.familyGroupIds) ? relationshipSource.familyGroupIds.slice() : (Array.isArray(metadataRelationships.familyGroupIds) ? metadataRelationships.familyGroupIds.slice() : []));
    var inflectionRelationIds = Array.isArray(relationshipSource.inflectionRelationIds) ? relationshipSource.inflectionRelationIds.slice() : (Array.isArray(source.inflectionRelationIds) ? source.inflectionRelationIds.slice() : (Array.isArray(metadataRelationships.inflectionRelationIds) ? metadataRelationships.inflectionRelationIds.slice() : (Array.isArray(meta.inflectionRelationIds) ? meta.inflectionRelationIds.slice() : [])));
    var sourceRegistrySource = Array.isArray(source.sources) && source.sources.every(function (item) { return item && typeof item === 'object' && item.id; })
      ? source.sources
      : (Array.isArray(source.sourceRegistry) ? source.sourceRegistry : (Array.isArray(meta.sources) ? meta.sources : (Array.isArray(meta.sourceRegistry) ? meta.sourceRegistry : [])));
    var sourceRegistry = sourceRegistrySource.map(function (item, index) {
      var entry = item || {};
      return {
        id: String(entry.id || 'source-' + (index + 1)),
        sourceType: String(entry.sourceType || entry.type || ''),
        title: String(entry.title || ''),
        url: String(entry.url || ''),
        version: String(entry.version || ''),
        commit: String(entry.commit || ''),
        license: String(entry.license || ''),
        attribution: Array.isArray(entry.attribution) ? entry.attribution.map(String) : [],
        evidenceScope: String(entry.evidenceScope || ''),
        rightsStatus: String(entry.rightsStatus || 'unverified'),
        notes: String(entry.notes || '')
      };
    });
    var reuseSource = Array.isArray(source.senseKeyReuse) ? source.senseKeyReuse : (Array.isArray(meta.senseKeyReuse) ? meta.senseKeyReuse : []);
    var senseKeyReuse = reuseSource.map(function (item) {
      var reuse = item || {};
      return {
        senseKey: String(reuse.senseKey || ''),
        meaningIds: Array.isArray(reuse.meaningIds) ? reuse.meaningIds.map(String) : [],
        reuseStatus: String(reuse.reuseStatus || 'unresolved_collision'),
        sourceIds: Array.isArray(reuse.sourceIds) ? reuse.sourceIds.map(String) : [],
        note: String(reuse.note || '')
      };
    });
    var collisionSource = Array.isArray(source.senseKeyCollisions) ? source.senseKeyCollisions : (Array.isArray(meta.senseKeyCollisions) ? meta.senseKeyCollisions : []);
    var senseKeyCollisions = collisionSource.map(function (item) {
      var collision = item || {};
      return {
        senseKey: String(collision.senseKey || ''),
        meaningIds: Array.isArray(collision.meaningIds) ? collision.meaningIds.map(String) : [],
        resolutionStatus: String(collision.resolutionStatus || 'unresolved'),
        sourceIds: Array.isArray(collision.sourceIds) ? collision.sourceIds.map(String) : [],
        note: String(collision.note || '')
      };
    });
    var inflectionSource = Array.isArray(source.inflectionForms) ? source.inflectionForms : (Array.isArray(meta.inflectionForms) ? meta.inflectionForms : []);
    var inflectionForms = inflectionSource.map(function (form, index) {
      var item = form || {};
      return {id:String(item.id || 'inflection-' + (index + 1)),surfaceForm:String(item.surfaceForm || item.form || ''),baseLemma:String(item.baseLemma || item.base_lemma || ''),feature:String(item.feature || item.features || item.label || ''),pos:String(item.pos || ''),relationType:String(item.relationType || item.relation_type || 'inflected_form_of'),direction:String(item.direction || 'base_to_surface'),status:String(item.status || 'candidate')};
    });
    var syllableCount = Number(meta.syllables) || null;
    var morphology = meta.morphology && typeof meta.morphology === 'object' ? meta.morphology : {};

    return {
      schemaVersion: 2,
      id: id,
      canonicalId: 'word:' + spelling.toLocaleLowerCase('en-US'),
      spelling: spelling,
      displaySpelling: spelling ? spelling.charAt(0).toLocaleUpperCase('en-US') + spelling.slice(1) : '',
      meanings: meanings,
      sources: sourceRegistry,
      senseKeyCollisions: senseKeyCollisions,
      senseKeyReuse: senseKeyReuse,
      legacyDefinition: definition,
      grammar: {
        partsOfSpeech: pos,
        usages: grammarUsages,
        taxonomy: Object.assign({}, taxonomySource),
        verification: meta.posVerification || grammarMeta.verification || 'source-unrecorded'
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
        familyGroupIds: familyGroupIds,
        inflectionRelationIds: inflectionRelationIds
      },
      inflectionForms: inflectionForms,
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
        sourceIds: Array.isArray(source.sourceIds) ? source.sourceIds.slice() : [],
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

    var compactMeanings = Boolean(opts.compactMeanings);
    var meaningPos = [];
    record.meanings.forEach(function (meaning) {
      var value = String(meaning.partOfSpeech || '').toLowerCase();
      if (value && meaningPos.indexOf(value) === -1) meaningPos.push(value);
    });
    var metadataPos = Array.isArray(record.grammar.partsOfSpeech) ? record.grammar.partsOfSpeech.map(function (item) { return String(item).toLowerCase(); }).filter(Boolean) : [];
    var preferredPosOrder = ['adjective', 'adverb', 'noun', 'verb', 'auxiliary verb', 'article', 'determiner', 'pronoun', 'preposition', 'conjunction', 'interjection', 'numeral'];
    var availablePos = preferredPosOrder.filter(function (item) { return meaningPos.indexOf(item) !== -1 || metadataPos.indexOf(item) !== -1; });
    meaningPos.concat(metadataPos).forEach(function (item) { if (availablePos.indexOf(item) === -1) availablePos.push(item); });
    var activePos = availablePos.find(function (item) { return meaningPos.indexOf(item) !== -1; }) || '';
    function posSlug(value) {
      return String(value || '').toLowerCase().replace(/[^a-z0-9_-]+/g, '-').replace(/^-+|-+$/g, '');
    }
    var pos = availablePos.length
      ? '<div class="word-pos-tabs" role="group" aria-label="Part of speech and meaning navigation">' + availablePos.map(function (item) {
          var label = String(item).charAt(0).toUpperCase() + String(item).slice(1);
          if (meaningPos.indexOf(item) === -1) {
            return '<span class="pos word-pos-pending" data-pos-pending="' + esc(item) + '" aria-label="Part of speech; meaning pending" title="Meaning pending">' + esc(label) + '</span>';
          }
          var groupId = record.id + '-meanings-' + posSlug(item);
          return '<span class="pos word-pos-tab' + (item === activePos ? ' is-active' : '') + '" role="button" tabindex="0" data-pos-select="' + esc(item) + '" aria-controls="' + esc(groupId) + '" aria-pressed="' + String(item === activePos) + '">' + esc(label) + '</span>';
        }).join('') + '</div>'
      : '';
    var syllable = record.syllables.count
      ? '<span class="syllable-count">' + (record.syllables.verification === 'estimated' ? '~' : '') + esc(record.syllables.count) + ' ' + (record.syllables.count === 1 ? 'syllable' : 'syllables') + '</span>'
      : '';
    var definitionPreviewLimit = Number(opts.definitionPreviewLimit) || 0;
    function renderMeaningItem(meaning, posValue) {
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
      var exampleHtml = (meaning.examples || []).map(function (example) {
        return '<p class="word-meaning-example">' + esc(typeof example === 'string' ? example : (example.text || example.example || '')) + '</p>';
      }).join('');
      var usageNoteHtml = (meaning.usageNotes || []).map(function (note) {
        var text = typeof note === 'string' ? note : (note.text || note.note || note.description || '');
        return text ? '<p class="word-meaning-usage-note">' + esc(text) + '</p>' : '';
      }).join('');
      return '<div class="word-meaning" data-meaning-pos="' + esc(posValue) + '" data-meaning-id="' + esc(meaning.id || '') + '"><p class="definition"' + (truncated ? ' data-definition-truncated="true" title="' + esc(fullDefinition) + '"' : '') + '>' + esc(definitionText) + '</p>' + exampleHtml + usageNoteHtml + '</div>';
    }
    var meanings = meaningPos.map(function (posValue) {
      var group = record.meanings.filter(function (meaning) {
        return String(meaning.partOfSpeech || '').toLowerCase() === posValue;
      });
      if (!group.length) return '';
      var label = posValue.charAt(0).toUpperCase() + posValue.slice(1);
      var groupHtml = '';
      if (compactMeanings && group.length > 2) {
        groupHtml = group.slice(0, 2).map(function (meaning) { return renderMeaningItem(meaning, posValue); }).join('');
        var moreHtml = group.slice(2).map(function (meaning) { return renderMeaningItem(meaning, posValue); }).join('');
        groupHtml += '<details class="word-meanings-more"><summary>Show ' + (group.length - 2) + ' more meanings</summary>' + moreHtml + '</details>';
      } else {
        groupHtml = group.map(function (meaning) { return renderMeaningItem(meaning, posValue); }).join('');
      }
      var groupId = record.id + '-meanings-' + posSlug(posValue);
      var groupHidden = compactMeanings && posValue !== activePos ? ' hidden' : '';
      return '<section id="' + esc(groupId) + '" class="word-meaning-group' + (posValue === activePos ? ' is-selected' : '') + '" data-pos-group="' + esc(posValue) + '"' + groupHidden + ' aria-label="' + esc(label) + ' meanings"><h3 class="word-meaning-group-title">' + esc(label) + '</h3><div class="word-meaning-list">' + groupHtml + '</div></section>';
    }).join('');
    var unclassifiedMeanings = record.meanings.filter(function (meaning) {
      return !String(meaning.partOfSpeech || '').trim();
    });
    var unclassifiedHtml = unclassifiedMeanings.map(function (meaning) { return renderMeaningItem(meaning, ''); }).join('');
    if (unclassifiedHtml) {
      meanings += compactMeanings
        ? '<div class="word-meaning-list word-meaning-list-unclassified">' + unclassifiedHtml + '</div>'
        : '<section class="word-meaning-group word-meaning-group-unclassified" aria-label="Unclassified meanings"><h3 class="word-meaning-group-title">Meaning awaiting POS review</h3><div class="word-meaning-list word-meaning-list-unclassified">' + unclassifiedHtml + '</div></section>';
    }
    var grammarUsageHtml = !compactMeanings ? (record.grammar.usages || []).map(function (usage) {
      var label = [usage.subtype, usage.construction, usage.scope, usage.register].filter(Boolean).join(' · ');
      var example = usage.example ? '<span class="word-grammar-usage-example">' + esc(usage.example) + '</span>' : '';
      return '<div class="word-grammar-usage" data-usage-pos="' + esc(usage.partOfSpeech || '') + '">' + (label ? '<span class="word-grammar-usage-label">' + esc(label) + '</span>' : '') + example + '</div>';
    }).join('') : '';
    if (grammarUsageHtml) grammarUsageHtml = '<div class="word-grammar-usages">' + grammarUsageHtml + '</div>';
    var formsHtml = '';
    if (!compactMeanings && Array.isArray(record.inflectionForms) && record.inflectionForms.length) {
      formsHtml = '<section class="word-inflection-forms" aria-label="Inflection forms"><h3>Forms</h3><ul>' + record.inflectionForms.map(function (form) {
        var label = form.label || form.surfaceForm || form.baseLemma || form.form || '';
        var feature = form.feature || form.relationType || 'Inflected form';
        var base = form.baseLemma && form.surfaceForm && form.direction !== 'surface_to_base' ? '<span class="word-inflection-base">Base: ' + esc(form.baseLemma) + '</span>' : '';
        return '<li class="word-inflection-form"><span class="word-inflection-form-label">' + esc(label) + '</span> <span class="word-inflection-feature">' + esc(feature) + '</span>' + base + '</li>';
      }).join('') + '</ul></section>';
    }
    var chunks = record.visualChunks.items.map(esc).join(' – ');
    var family = opts.familyHtml ? '<details class="family-tree-toggle"><summary><span class="family-tree-show">Show family tree</span><span class="family-tree-hide">Hide family tree</span></summary><div class="family-tree-content">' + opts.familyHtml + '</div></details>' : '';
    var partControl = '<span class="part-toggle" role="button" tabindex="0" data-parts-toggle="' + esc(record.id) + '" aria-label="Toggle likely prefix and suffix highlighting" aria-pressed="' + String(showParts) + '" title="' + (parts.length ? 'Toggle prefix and suffix highlighting' : 'No likely prefix or suffix detected yet') + '">P/S</span>';

    var pendingNotice = record.legacy.pendingFamily ? '<p class="word-pending-note">This word is connected to the family, but its vocabulary entry has not been added or verified yet.</p>' : '';
    var chunkEdit = record.legacy.pendingFamily ? '<button class="chunk-edit word-icon-button" type="button" disabled aria-label="Edit chunks unavailable" title="Chunk editing is unavailable until this word has a vocabulary record">' + icon('edit') + '</button>' : '<button class="chunk-edit word-icon-button" data-edit="' + esc(record.id) + '" title="Edit visual spelling chunks" aria-label="Edit chunks for ' + esc(spelling) + '">' + icon('edit') + '</button>';

    return '<article class="word-card" data-id="' + esc(record.id) + '" data-word-card-version="2" data-compact-meanings="' + String(compactMeanings) + '">' +
      '<div class="word-head"><button class="word-open" type="button" data-open-word="' + esc(record.spelling) + '" aria-label="Open ' + esc(spelling) + ' as the active WordCard"><span class="word">' + wordHtml + '</span></button>' +
      '<button class="word-listen word-icon-button" type="button" data-audio="' + esc(spelling) + '" title="Listen to this word" aria-label="Listen to ' + esc(spelling) + '">' + icon('sound') + '</button>' +
      '<button class="collection-add word-icon-button" type="button" data-collection-add="' + esc(record.spelling) + '" title="Add to a study collection" aria-label="Add ' + esc(record.spelling) + ' to a study collection">' + icon('add') + '</button>' +
      '<button class="star word-icon-button ' + (record.learning.favorite ? 'on' : '') + '" data-fav="' + esc(record.id) + '" title="' + (record.learning.favorite ? 'Remove from favorites' : 'Add to favorites') + '" aria-label="' + (record.learning.favorite ? 'Remove from favorites' : 'Add to favorites') + '" aria-pressed="' + String(record.learning.favorite) + '">' + (record.learning.favorite ? '★' : '☆') + '</button></div>' +
      '<div class="word-meta">' + pos + syllable + partControl + '</div>' +
      grammarUsageHtml +
      pendingNotice +
      '<div class="chunks-row"><div class="chunks">' + chunks + '</div>' + chunkEdit + '</div>' +
      meanings +
      formsHtml +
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
      if (!tab || (tab.dataset && tab.dataset.posSelectBound === 'true')) return;
      var card = tab.closest('.word-card');
      if (!card) return;
      var selected = String(tab.getAttribute('data-pos-select') || '').toLowerCase();
      card.querySelectorAll('[data-pos-select]').forEach(function (button) {
        var active = String(button.getAttribute('data-pos-select') || '').toLowerCase() === selected;
        button.classList.toggle('is-active', active);
        button.setAttribute('aria-pressed', String(active));
      });
      var compact = card.getAttribute('data-compact-meanings') === 'true';
      if (compact) {
        card.querySelectorAll('[data-pos-group]').forEach(function (group) {
          var active = String(group.getAttribute('data-pos-group') || '').toLowerCase() === selected;
          group.classList.toggle('is-selected', active);
          group.hidden = !active;
        });
        card.querySelectorAll('[data-meaning-pos]').forEach(function (meaning) {
          meaning.hidden = String(meaning.getAttribute('data-meaning-pos') || '').toLowerCase() !== selected;
        });
      } else {
        var target = null;
        card.querySelectorAll('[data-pos-group]').forEach(function (group) {
          var active = String(group.getAttribute('data-pos-group') || '').toLowerCase() === selected;
          group.classList.toggle('is-selected', active);
          group.hidden = false;
          if (active) target = group;
        });
        if (target && typeof target.scrollIntoView === 'function') target.scrollIntoView({behavior:'smooth',block:'nearest'});
      }
    }, true);
  }

  global.BokuWordCard = Object.freeze({
    schemaVersion: 2,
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

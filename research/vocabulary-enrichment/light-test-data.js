/* Boku Light test enrichment.
 * TEST DATA ONLY: POS switching and multiple-meaning behaviour.
 * Definitions are learner-facing paraphrases. OEWN synset alignment remains pending review.
 */
(function (global) {
  'use strict';
  global.BokuLightEnrichment = Object.freeze({
    word: 'light',
    status: 'test-only-review-required',
    source: {
      name: 'Open English WordNet',
      release: '2025-edition',
      license: 'CC BY 4.0',
      url: 'https://github.com/globalwordnet/english-wordnet/releases/tag/2025-edition',
      attribution: 'Open English WordNet Community and Princeton WordNet',
      note: 'Synset IDs and one-to-one sense alignment must be confirmed against the pinned release before production import.'
    },
    partsOfSpeech: ['noun', 'verb', 'adjective', 'adverb'],
    meanings: [
      {id:'light-n-01',partOfSpeech:'noun',definition:'The natural or artificial energy that makes things visible and allows the eyes to see.',examples:[],verification:'review-required',sources:[{name:'Open English WordNet 2025',sourceSynsetId:null,license:'CC BY 4.0'}]},
      {id:'light-n-02',partOfSpeech:'noun',definition:'The brightness or illumination that comes from a source such as the sun, a lamp, or a candle.',examples:[],verification:'review-required',sources:[{name:'Open English WordNet 2025',sourceSynsetId:null,license:'CC BY 4.0'}]},
      {id:'light-n-03',partOfSpeech:'noun',definition:'A device that produces light, such as a lamp, bulb, or traffic signal.',examples:[],verification:'review-required',sources:[{name:'Open English WordNet 2025',sourceSynsetId:null,license:'CC BY 4.0'}]},
      {id:'light-n-04',partOfSpeech:'noun',definition:'A way of seeing, understanding, or explaining a person, event, or situation.',examples:[],verification:'review-required',sources:[{name:'Open English WordNet 2025',sourceSynsetId:null,license:'CC BY 4.0'}]},
      {id:'light-n-05',partOfSpeech:'noun',definition:'A source of understanding, knowledge, or guidance.',examples:[],verification:'review-required',sources:[{name:'Open English WordNet 2025',sourceSynsetId:null,license:'CC BY 4.0'}]},
      {id:'light-v-01',partOfSpeech:'verb',definition:'To provide light to a place or object so that it can be seen.',examples:[],verification:'review-required',sources:[{name:'Open English WordNet 2025',sourceSynsetId:null,license:'CC BY 4.0'}]},
      {id:'light-v-03',partOfSpeech:'verb',definition:'To become bright or begin to shine.',examples:[],verification:'review-required',sources:[{name:'Open English WordNet 2025',sourceSynsetId:null,license:'CC BY 4.0'}]},
      {id:'light-a-01',partOfSpeech:'adjective',definition:'Weighing comparatively little; not heavy.',examples:[],verification:'legacy-definition-retained',sources:[{name:'Existing Boku vocabulary definition',sourceSynsetId:null,license:'Existing-data lineage under review'}]},
      {id:'light-a-02',partOfSpeech:'adjective',definition:'Having a pale colour or a low degree of darkness.',examples:[],verification:'review-required',sources:[{name:'Open English WordNet 2025',sourceSynsetId:null,license:'CC BY 4.0'}]},
      {id:'light-a-03',partOfSpeech:'adjective',definition:'Filled with or receiving a good amount of light; bright.',examples:[],verification:'review-required',sources:[{name:'Open English WordNet 2025',sourceSynsetId:null,license:'CC BY 4.0'}]},
      {id:'light-a-04',partOfSpeech:'adjective',definition:'Small in amount, degree, or intensity.',examples:[],verification:'review-required',sources:[{name:'Open English WordNet 2025',sourceSynsetId:null,license:'CC BY 4.0'}]},
      {id:'light-a-05',partOfSpeech:'adjective',definition:'Not difficult, serious, or demanding; requiring little effort.',examples:[],verification:'review-required',sources:[{name:'Open English WordNet 2025',sourceSynsetId:null,license:'CC BY 4.0'}]},
      {id:'light-a-06',partOfSpeech:'adjective',definition:'Moving easily and gracefully; not heavy or awkward in movement.',examples:[],verification:'review-required',sources:[{name:'Open English WordNet 2025',sourceSynsetId:null,license:'CC BY 4.0'}]},
      {id:'light-r-01',partOfSpeech:'adverb',definition:'With little weight or baggage; carrying only a small amount.',examples:[],verification:'usage-and-pos-review-required',sources:[{name:'Open English WordNet 2025',sourceSynsetId:null,license:'CC BY 4.0'}]}
    ]
  });
})(window);

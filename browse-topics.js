/* Mobile Browse renderer. Desktop Browse remains owned by desktop-browse.js. */
(function () {
  'use strict';

  const media = window.matchMedia ? window.matchMedia('(max-width:600px)') : { matches: window.innerWidth <= 600 };
  const $ = id => document.getElementById(id);
  const bridge = () => window.BokuBrowseBridge;
  const search = $('search');
  const category = $('filter');
  const letterNav = $('browseAlphabet');
  const listRoot = $('wordList');
  const pageNav = $('wordPagination');
  const alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split('');
  let initialized = false;
  let page = 0;
  let activeLetter = '';
  let selectionMode = false;
  const pageSize = 16;

  function disableMobileSpellingCorrections() {
    if (!media.matches) return;
    document.querySelectorAll('#morphAnswer,#changeAnswer,#newWord,[data-answer],[data-practice-answer]').forEach(input => {
      input.setAttribute('autocorrect', 'off');
      input.setAttribute('autocapitalize', 'off');
      input.setAttribute('autocomplete', 'off');
      input.setAttribute('spellcheck', 'false');
    });
  }

  function words() {
    const source = bridge()?.words;
    return Array.isArray(source) ? source.filter(item => item && item.word) : [];
  }

  function baseWords() {
    const search = $('search');
    const category = $('filter');
    const query = search ? search.value.trim().toLocaleLowerCase('en-US') : '';
    const selectedCategory = category ? category.value : 'all';
    const favorites = bridge()?.favorites || new Set();
    return words().filter(item => {
      const spelling = String(item.word);
      const key = bridge().normalizeWordKey(spelling);
      const queryMatch = !query || spelling.toLocaleLowerCase('en-US').includes(query);
      const categoryMatch = selectedCategory === 'all' ||
        (selectedCategory === 'favorites' ? favorites.has(key) :
          selectedCategory === 'custom' ? Boolean(item.custom) :
            !item.custom && Number(item.group) === Number(selectedCategory));
      return queryMatch && categoryMatch;
    }).sort((a, b) => String(a.word).localeCompare(String(b.word), 'en', { sensitivity: 'base' }));
  }

  function renderLetterNav(words) {
    const root = $('browseAlphabet');
    if (!root) return;
    const counts = new Map();
    words.forEach(item => {
      const letter = String(item.word).charAt(0).toLocaleUpperCase('en-US');
      if (/^[A-Z]$/.test(letter)) counts.set(letter, (counts.get(letter) || 0) + 1);
    });
    if (activeLetter && !counts.has(activeLetter)) activeLetter = '';
    root.innerHTML = '<button type="button" data-letter="" class="' + (!activeLetter ? 'active' : '') + '" aria-pressed="' + (!activeLetter) + '">All</button>' +
      alphabet.map(letter => '<button type="button" data-letter="' + letter + '" ' +
        (counts.has(letter) ? '' : 'disabled') + ' class="' + (activeLetter === letter ? 'active' : '') +
        '" aria-label="' + letter + ', ' + (counts.get(letter) || 0) + ' words" aria-pressed="' +
        (activeLetter === letter) + '">' + letter + '</button>').join('');
  }

  function renderPagination(pageCount) {
    const root = $('wordPagination');
    if (!root) return;
    const previous = $('prevPage');
    const next = $('nextPage');
    const info = $('pageInfo');
    if (previous) previous.disabled = page <= 0;
    if (next) next.disabled = page >= pageCount - 1;
    if (info) info.textContent = 'Page ' + (page + 1) + ' of ' + pageCount;
    root.classList.toggle('hidden', pageCount <= 1);
    root.querySelector('.browse-page-jump')?.classList.add('hidden');
  }

  function renderBrowse() {
    if (!media.matches) return;
    const panel = $('wordBrowsePanel');
    const list = listRoot;
    if (!panel || panel.classList.contains('hidden') || !list) return;

    const base = baseWords();
    renderLetterNav(base);
    const matches = activeLetter ? base.filter(item => String(item.word).toLocaleUpperCase('en-US').startsWith(activeLetter)) : base;
    const pageCount = Math.max(1, Math.ceil(matches.length / pageSize));
    page = Math.max(0, Math.min(page, pageCount - 1));
    const start = page * pageSize;
    const visible = matches.slice(start, start + pageSize);
    const selected = bridge().collectionSelection || new Set();
    const searchValue = $('search')?.value.trim() || '';
    const category = $('filter');
    const title = $('browseTitle');
    const summary = $('summary');
    if (title) title.textContent = searchValue ? 'Search results' : (category?.value === 'all' ? 'Browse all words' : 'Browse ' + (category?.options[category.selectedIndex]?.text || 'words'));
    if (summary) summary.textContent = matches.length
      ? 'Showing ' + (start + 1) + '–' + Math.min(start + pageSize, matches.length) + ' of ' + matches.length.toLocaleString() + ' words' +
        (activeLetter ? ' beginning with ' + activeLetter : '') + ' · ' + base.length.toLocaleString() + ' match your filters'
      : 'No words match this search or filter.';

    list.classList.add('browse-word-grid');
    list.classList.toggle('selection-mode', selectionMode);
    list.innerHTML = visible.map(item => {
      const spelling = String(item.word);
      const key = bridge().normalizeWordKey(spelling);
      const checked = selected.has(key);
      const card = bridge().renderCard(item, { definitionPreviewLimit: 80 });
      return '<article class="browse-word-entry ' + (checked ? 'is-selected' : '') + '">' +
        '<button type="button" class="browse-card-select" data-collection-select="' + bridge().esc(key) +
        '" aria-label="' + (checked ? 'Deselect ' : 'Select ') + bridge().esc(spelling) +
        '" aria-pressed="' + checked + '" tabindex="' + (selectionMode ? '0' : '-1') +
        '"><span aria-hidden="true">' + (checked ? '✓' : '') + '</span></button>' +
        '<div class="boku-shelf-card secondary-card-view" data-secondary-card-view="true">' + card + '</div></article>';
    }).join('') || '<p class="browse-empty" role="status">No words found. Try another search, category, or letter.</p>';

    const modeButton = $('browseSelectionToggle');
    if (modeButton) {
      modeButton.textContent = selectionMode ? 'Done' : 'Select';
      modeButton.setAttribute('aria-pressed', String(selectionMode));
    }
    const tools = $('browseSelectionTools');
    if (tools) tools.classList.toggle('selection-tools-active', selectionMode);
    const wireframe = $('wireframeCategory');
    if (wireframe && category) wireframe.value = category.value;
    bridge().bindCardActions(list);
    bridge().updateSelection();
    renderPagination(pageCount);
  }

  window.BokuMobileBrowseRender = renderBrowse;

  function showTopics() { if (typeof window.BokuVocabularyTopicsShow === 'function') window.BokuVocabularyTopicsShow(); }
  function renderTopics() { if (typeof window.BokuVocabularyTopicsRender === 'function') window.BokuVocabularyTopicsRender(); }

  function initialize() {
    if (!media.matches || initialized) return;
    initialized = true;
    disableMobileSpellingCorrections();

    $('tabBrowse')?.addEventListener('click', () => {
      document.body.classList.add('browse-view-active', 'mobile-browse-active');
      $('topicsSection')?.classList.add('hidden');
      page = 0;
      activeLetter = '';
      requestAnimationFrame(renderBrowse);
    });
    document.getElementById('tabTopics').addEventListener('click',showTopics);
    $('tabWords')?.addEventListener('click', () => {
      document.body.classList.remove('browse-view-active', 'mobile-browse-active');
    });
    document.addEventListener('boku:word-home', () => {
      document.body.classList.remove('browse-view-active', 'mobile-browse-active');
    });
    $('tabReading')?.addEventListener('click', () => document.body.classList.remove('browse-view-active', 'mobile-browse-active'));

    search?.addEventListener('input', () => { page = 0; activeLetter = ''; renderBrowse(); });
    category?.addEventListener('change', () => { page = 0; activeLetter = ''; renderBrowse(); });
    letterNav?.addEventListener('click', event => {
      const button = event.target.closest('[data-letter]');
      if (!button || button.disabled) return;
      activeLetter = button.dataset.mobileLetter || '';
      page = 0;
      renderBrowse();
    });
    $('prevPage')?.addEventListener('click', () => { if (page > 0) { page -= 1; renderBrowse(); } });
    $('nextPage')?.addEventListener('click', () => { page += 1; renderBrowse(); });
    pageNav?.addEventListener('click', event => {
      const button = event.target.closest('[data-mobile-page]');
      if (!button) return;
      page = Number(button.dataset.mobilePage) || 0;
      renderBrowse();
    });
    $('browseSelectionToggle')?.addEventListener('click', () => {
      selectionMode = !selectionMode;
      renderBrowse();
    });
    if (!window.BokuDesktopBrowse) {
      listRoot?.addEventListener('click', event => {
        const select = event.target.closest('[data-collection-select]');
        if (!select) return;
        event.preventDefault();
        event.stopPropagation();
        const key = select.dataset.collectionSelect;
        const selected = bridge().collectionSelection;
        if (selected.has(key)) selected.delete(key);
        else selected.add(key);
        renderBrowse();
      }, true);
    }
    document.addEventListener('boku:app-render', renderBrowse);
    if (typeof window.BokuVocabularyTopicsShow === 'function') {
      $('tabTopics')?.addEventListener('click', () => window.BokuVocabularyTopicsShow());
    }
    renderBrowse();
  }

  if (typeof media.addEventListener === 'function') {
    media.addEventListener('change', () => {
      if (media.matches) {
        initialize();
        if (!$('wordBrowsePanel')?.classList.contains('hidden')) document.body.classList.add('browse-view-active', 'mobile-browse-active');
        renderBrowse();
      }
      else {
        document.body.classList.remove('browse-view-active', 'mobile-browse-active');
        if (!$('wordBrowsePanel')?.classList.contains('hidden')) window.BokuDesktopBrowse?.render();
      }
    });
  }
  initialize();
})();

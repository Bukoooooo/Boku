(function () {
  'use strict';
  if (!window.matchMedia || !window.matchMedia('(max-width: 600px)').matches) return;

  const PAGE_SIZE = 4;
  // Mobile uses every history entry, split into pages; desktop keeps its existing preview behavior.
  if (typeof showAllWordHistory !== 'undefined') showAllWordHistory = true;
  if (typeof renderWordHistory === 'function') renderWordHistory();
  const targets = [
    { id: 'wordHistoryList', card: '.secondary-card-view', label: 'Viewing History' },
    { id: 'bokuWordShelfGrid', card: '.boku-shelf-card', label: 'Random Words' }
  ];

  function makeButton(label, direction) {
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'mobile-swipe-arrow';
    button.textContent = direction < 0 ? '‹' : '›';
    button.setAttribute('aria-label', label);
    return button;
  }

  function paginate(container, cardSelector, label) {
    if (!container || container.querySelector(':scope > .mobile-swipe-viewport')) return;
    const cards = Array.from(container.children).filter(node => node.matches(cardSelector));
    if (!cards.length) return;

    const viewport = document.createElement('div');
    viewport.className = 'mobile-swipe-viewport';
    viewport.setAttribute('role', 'group');
    viewport.setAttribute('aria-label', label + ' pages');

    const pages = [];
    for (let start = 0; start < cards.length; start += PAGE_SIZE) {
      const page = document.createElement('section');
      page.className = 'mobile-swipe-page';
      page.setAttribute('aria-label', label + ' page ' + (pages.length + 1));
      cards.slice(start, start + PAGE_SIZE).forEach(card => page.appendChild(card));
      viewport.appendChild(page);
      pages.push(page);
    }

    const controls = document.createElement('div');
    controls.className = 'mobile-swipe-controls';
    controls.setAttribute('aria-label', label + ' pagination');
    const previous = makeButton('Previous ' + label + ' page', -1);
    const count = document.createElement('span');
    count.className = 'mobile-swipe-count';
    count.setAttribute('aria-live', 'polite');
    const next = makeButton('Next ' + label + ' page', 1);
    controls.append(previous, count, next);
    container.replaceChildren(viewport, controls);

    let activePage = 0;
    function goTo(index) {
      const target = Math.max(0, Math.min(pages.length - 1, index));
      viewport.scrollTo({ left: target * viewport.clientWidth, behavior: 'smooth' });
      update(target);
    }
    function update(index) {
      activePage = Math.max(0, Math.min(pages.length - 1, index));
      count.textContent = (activePage + 1) + ' / ' + pages.length;
      previous.disabled = activePage === 0;
      next.disabled = activePage === pages.length - 1;
    }
    previous.addEventListener('click', () => goTo(activePage - 1));
    next.addEventListener('click', () => goTo(activePage + 1));
    let scrollFrame = 0;
    viewport.addEventListener('scroll', () => {
      if (scrollFrame) cancelAnimationFrame(scrollFrame);
      scrollFrame = requestAnimationFrame(() => {
        update(Math.round(viewport.scrollLeft / Math.max(1, viewport.clientWidth)));
        scrollFrame = 0;
      });
    }, { passive: true });
    window.addEventListener('resize', () => goTo(activePage), { passive: true });
    update(0);
  }

  targets.forEach(target => {
    const container = document.getElementById(target.id);
    if (!container) return;
    const observer = new MutationObserver(() => paginate(container, target.card, target.label));
    observer.observe(container, { childList: true });
    paginate(container, target.card, target.label);
  });
})();

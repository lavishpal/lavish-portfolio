const filters = document.querySelector('.writing-tools');
if (filters) {
  const search = filters.querySelector('input');
  const topic = filters.querySelector('select');
  const entries = Array.from(document.querySelectorAll('.post-entry'), element => ({
    element,
    text: [element.querySelector('h2'), element.querySelector('p')].map(n => n.textContent.toLowerCase()).join(' '),
    tags: Array.from(element.querySelectorAll('.post-tags li'), n => n.textContent)
  }));
  function filterArticles() {
    let count = 0;
    for (const entry of entries) {
      const matches = entry.text.includes(search.value.trim().toLowerCase()) &&
        (!topic.value || entry.tags.includes(topic.value));
      entry.element.hidden = !matches;
      if (matches) count++;
    }
    document.querySelector('#no-posts').hidden = count > 0;
  }
  search.addEventListener('input', filterArticles);
  topic.addEventListener('change', filterArticles);
  filters.hidden = false;
  filterArticles();
}

for (const block of document.querySelectorAll('.post-body pre > code')) {
  const controls = document.createElement('div');
  controls.className = 'code-tools';
  const language = document.createElement('span');
  language.textContent = block.className.replace(/^language-/, '') || 'Code';
  const copy = document.createElement('button');
  copy.type = 'button';
  copy.textContent = 'Copy code';
  copy.setAttribute('aria-live', 'polite');
  copy.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(block.textContent);
      copy.textContent = 'Copied';
    } catch {
      const range = document.createRange();
      range.selectNodeContents(block);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      copy.textContent = 'Code selected';
    }
    setTimeout(() => { copy.textContent = 'Copy code'; }, 2000);
  });
  controls.append(language, copy);
  block.parentElement.before(controls);
}

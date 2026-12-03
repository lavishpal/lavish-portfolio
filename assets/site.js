const menu = document.querySelector('#menu');
const navigation = document.querySelector('#navigation');
menu.hidden = false;
function toggleMenu(open) {
  menu.setAttribute('aria-expanded', String(open));
  navigation.classList.toggle('open', open);
}
menu.addEventListener('click', () => toggleMenu(menu.getAttribute('aria-expanded') === 'false'));
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
    toggleMenu(false);
    menu.focus();
  }
});
if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (entry.isIntersecting) {
        entry.target.classList.add('arrived');
        observer.unobserve(entry.target);
      }
    }
  });
  document.querySelectorAll('article, #projects').forEach(element => observer.observe(element));
}
const legacy = {projects:'projects', writing:'writing', talks:'talks', experience:'experience', contact:'contact'};
if (/\/(index\.html)?$/.test(location.pathname) && Object.hasOwn(legacy, location.hash.slice(1))) {
  location.replace(legacy[location.hash.slice(1)] + '.html');
}

const homeHero = document.querySelector('.hero#about');
if (homeHero) {
  const script = document.createElement('script');
  script.src = 'assets/pipeline.js';
  document.head.append(script);
}

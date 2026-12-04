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
const legacy = {projects:'projects', writing:'writing', talks:'talks', experience:'experience', contact:'contact'};
if (/\/(index\.html)?$/.test(location.pathname) && Object.hasOwn(legacy, location.hash.slice(1))) {
  location.replace(legacy[location.hash.slice(1)] + '.html');
}

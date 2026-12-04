const menuButton = document.querySelector('.menu-toggle');
const navigation = document.querySelector('#primary-nav');

menuButton.addEventListener('click', () => {
  const expanded = menuButton.getAttribute('aria-expanded') === 'true';
  menuButton.setAttribute('aria-expanded', String(!expanded));
});

navigation.addEventListener('click', event => {
  if (event.target.closest('a')) menuButton.setAttribute('aria-expanded', 'false');
});

document.addEventListener('keydown', event => {
  if (event.key === 'Escape') menuButton.setAttribute('aria-expanded', 'false');
});

const gallery = document.querySelector('[data-fade-gallery]');
const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
if (gallery && !reducedMotion.matches) {
  const slides = [...gallery.querySelectorAll('.hero-slide')];
  let active = 0;
  window.setInterval(() => {
    if (document.hidden) return;
    slides[active].classList.remove('is-active');
    active = (active + 1) % slides.length;
    slides[active].classList.add('is-active');
  }, 6500);
}

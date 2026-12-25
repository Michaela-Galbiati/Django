(() => {
  'use strict';
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  document.querySelectorAll('[data-carousel]').forEach(carousel => {
    const track = carousel.querySelector('.carousel-track');
    const slides = [...track.querySelectorAll('[data-slide]')];
    const previous = carousel.querySelector('[data-prev]');
    const next = carousel.querySelector('[data-next]');
    const indicators = [...carousel.querySelectorAll('[data-to]')];
    const position = carousel.querySelector('[data-position]');
    if (slides.length < 2) return;
    carousel.querySelector('.carousel-controls').hidden = false;
    carousel.querySelector('.carousel-dots').hidden = false;
    let active = 0, frame = 0;
    const pad = n => String(n).padStart(2, '0');
    const offset = index => slides[index].offsetLeft - slides[0].offsetLeft;
    function update() {
      const nearest = slides.reduce((best, slide, i) => Math.abs(offset(i)-track.scrollLeft) < Math.abs(offset(best)-track.scrollLeft) ? i : best, 0);
      active = nearest;
      position.textContent = pad(active + 1) + ' / ' + pad(slides.length);
      previous.disabled = active === 0;
      next.disabled = active === slides.length - 1;
      indicators.forEach((indicator, i) => { if (i === active) indicator.setAttribute('aria-current','true'); else indicator.removeAttribute('aria-current'); });
      slides.forEach((slide,i) => slide.classList.toggle('is-current',i === active));
    }
    function go(index) {
      index = Math.min(slides.length - 1, Math.max(0,index));
      track.scrollTo({left: offset(index), behavior: reduced.matches ? 'auto' : 'smooth'});
    }
    previous.addEventListener('click', () => go(active - 1));
    next.addEventListener('click', () => go(active + 1));
    indicators.forEach(indicator => indicator.addEventListener('click', () => go(Number(indicator.dataset.to))));
    track.addEventListener('scroll', () => { cancelAnimationFrame(frame); frame = requestAnimationFrame(update); }, {passive:true});
    track.addEventListener('keydown', event => {
      if (event.target !== track) return;
      if (event.key === 'ArrowRight' || event.key === 'ArrowLeft') {
        event.preventDefault(); go(active + (event.key === 'ArrowRight' ? 1 : -1));
      } else if (event.key === 'Home' || event.key === 'End') {
        event.preventDefault(); go(event.key === 'Home' ? 0 : slides.length - 1);
      }
    });
    addEventListener('resize', update, {passive:true});
    update();
  });
  if (!reduced.matches && 'IntersectionObserver' in window) {
    const observer = new IntersectionObserver(entries => entries.forEach(entry => {
      if (entry.isIntersecting) {entry.target.classList.add('in-view'); observer.unobserve(entry.target);}
    }), {threshold:.12});
    document.querySelectorAll('.reveal').forEach(element => observer.observe(element));
  }
  const progress = document.querySelector('.reading-progress');
  if (progress) {
    const update = () => {
      const limit = document.documentElement.scrollHeight - innerHeight;
      progress.style.transform = 'scaleX(' + (limit > 0 ? Math.min(1, Math.max(0, scrollY / limit)) : 1) + ')';
    };
    addEventListener('scroll', update, {passive:true});
    addEventListener('resize', update, {passive:true});
    update();
  }
})();

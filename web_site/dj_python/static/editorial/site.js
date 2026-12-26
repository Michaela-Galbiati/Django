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

;window.__mgMenuOptions={"bg": "#63142a", "fg": "#fff0ed", "accent": "#ea8899", "title": "Editorial"};
;(()=>{
  if(window.__mgMenuInstalled)return;window.__mgMenuInstalled=true;
  const opts=window.__mgMenuOptions||{}, mobile=matchMedia('(max-width:800px)');
  let original=null,trigger=null,layer=null,scrollBefore='',open=false;
  const label='Menu', cleanName=n=>(n.innerText||n.textContent||'').trim().replace(/\s+/g,' ');
  const init=()=>{
    const nav=document.querySelector('header nav[aria-label], .sidebar nav[aria-label]');
    if(!nav||!nav.querySelector('a[href]')){if(open)close(false);return}
    if(nav===original&&trigger?.isConnected)return;
    if(open)close(false);
    trigger?.remove();original=nav;
    nav.setAttribute('data-mg-menu-source','');document.documentElement.setAttribute('data-mg-menu-ready','');
    const sidebar=!!nav.closest('.sidebar');document.documentElement.classList.toggle('mg-sidebar-menu',sidebar);
    trigger=document.createElement('button');trigger.className='mg-menu-open';trigger.type='button';trigger.setAttribute('aria-expanded','false');trigger.setAttribute('aria-controls','mg-menu-layer');trigger.setAttribute('aria-label','Abrir menu');trigger.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg><span>Menu</span>';
    if(sidebar){const old=document.querySelector('header .mobile-toggle');if(old)old.after(trigger);else document.querySelector('header')?.append(trigger)}
    else (nav.parentElement.querySelector(".masthead")||nav.parentElement).append(trigger);
    trigger.addEventListener('click',show);
  };
  function ensure(){
    if(layer)return;
    layer=document.createElement('dialog');layer.className='mg-menu-layer';layer.id='mg-menu-layer';layer.setAttribute('aria-labelledby','mg-menu-title');
    layer.style.setProperty('--mg-nav-bg',opts.bg||'#fefcf9');layer.style.setProperty('--mg-nav-fg',opts.fg||'#18253b');layer.style.setProperty('--mg-nav-accent',opts.accent||'#6ea4ec');
    layer.innerHTML='<div class="mg-menu-head"><strong class="mg-menu-title" id="mg-menu-title"></strong><button type="button" class="mg-menu-close" aria-label="Fechar menu">×</button></div><div class="mg-menu-links"></div>';
    layer.querySelector('.mg-menu-title').textContent=opts.title||label;
    layer.querySelector('.mg-menu-close').addEventListener('click',()=>close(true));
    layer.addEventListener('cancel',e=>{e.preventDefault();close(true)});
    layer.addEventListener('click',e=>{if(e.target===layer){const r=layer.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)close(true)}});
    layer.addEventListener('keydown',e=>{if(e.key!=='Tab')return;const all=[...layer.querySelectorAll('button,a[href]')];if(!all.length)return;if(e.shiftKey&&document.activeElement===all[0]){e.preventDefault();all.at(-1).focus()}else if(!e.shiftKey&&document.activeElement===all.at(-1)){e.preventDefault();all[0].focus()}});
    document.body.append(layer);
  }
  function show(){if(open||!mobile.matches||!original?.isConnected)return;
    ensure();const list=layer.querySelector('.mg-menu-links');list.replaceChildren();
    const entries=[...original.querySelectorAll('a[href]')];
    if(original.closest('.sidebar'))entries.push(...original.closest('.sidebar').querySelectorAll('.side-bottom button'));
    for(const item of entries){const kind=item.matches('a')?'a':'button';const link=document.createElement(kind);if(kind==='a')link.href=item.href;else link.type='button';
      link.textContent=cleanName(item)||item.getAttribute('aria-label')||'Opção';if(item.getAttribute('aria-current'))link.setAttribute('aria-current',item.getAttribute('aria-current'));
      link.addEventListener('click',e=>{if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;e.preventDefault();close(false);item.click()});list.append(link)}
    if(typeof layer.showModal!=='function')return;
    open=true;scrollBefore=document.documentElement.style.overflow;document.documentElement.classList.add('mg-menu-scroll');trigger.setAttribute('aria-expanded','true');layer.showModal();layer.querySelector('.mg-menu-close').focus();
  }
  function close(restore=true){if(!open)return;open=false;layer?.close();document.documentElement.classList.remove('mg-menu-scroll');document.documentElement.style.overflow=scrollBefore;trigger?.setAttribute('aria-expanded','false');if(restore&&trigger?.isConnected&&mobile.matches)trigger.focus({preventScroll:true})}
  mobile.addEventListener('change',()=>close(false));window.addEventListener('hashchange',()=>close(false));window.addEventListener('popstate',()=>close(false));
  const run=()=>{init();new MutationObserver(init).observe(document.body,{childList:true,subtree:true})};if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',run,{once:true});else run();
})()


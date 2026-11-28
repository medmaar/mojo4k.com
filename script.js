(() => {
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Nav: glass state on scroll
  const nav = document.getElementById('nav');
  const hero = document.getElementById('heroFrame');
  const onScroll = () => {
    const y = window.scrollY;
    nav.classList.toggle('is-scrolled', y > window.innerHeight * 0.6);

    // Hero frame shrinks into a rounded card as you scroll (Conwest-style)
    if (hero && !reduce) {
      const p = Math.min(Math.max(y / (window.innerHeight * 0.8), 0), 1);
      hero.style.transform = `scale(${1 - p * 0.06})`;
      hero.style.borderRadius = `${p * 18}px`;
    }
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Hero slideshow
  const slides = [...document.querySelectorAll('.hero__slide')];
  if (slides.length > 1 && !reduce) {
    let cur = 0;
    setInterval(() => {
      slides[cur].classList.remove('is-active');
      cur = (cur + 1) % slides.length;
      slides[cur].loading = 'eager';
      slides[cur].classList.add('is-active');
    }, 6000);
  }

  // Mobile menu
  const burger = document.getElementById('burger');
  const overlay = document.getElementById('overlay');
  const setMenu = (open) => {
    burger.setAttribute('aria-expanded', String(open));
    burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    document.body.classList.toggle('menu-open', open);
    if (open) {
      overlay.hidden = false;
      requestAnimationFrame(() => overlay.classList.add('is-open'));
    } else {
      overlay.classList.remove('is-open');
      setTimeout(() => { if (!overlay.classList.contains('is-open')) overlay.hidden = true; }, 240);
    }
  };
  burger.addEventListener('click', () => setMenu(burger.getAttribute('aria-expanded') !== 'true'));
  overlay.addEventListener('click', (e) => { if (e.target.closest('a')) setMenu(false); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') setMenu(false); });

  // Active nav link
  const links = [...document.querySelectorAll('.nav__links a')];
  const sections = links.map((a) => document.querySelector(a.getAttribute('href'))).filter(Boolean);
  const spy = new IntersectionObserver((entries) => {
    entries.forEach((en) => {
      if (en.isIntersecting) {
        links.forEach((a) => a.classList.toggle('is-active', a.getAttribute('href') === '#' + en.target.id));
      }
    });
  }, { rootMargin: '-45% 0px -50% 0px' });
  sections.forEach((s) => spy.observe(s));

  // Word reveal
  document.querySelectorAll('.reveal-words').forEach((el) => {
    const words = el.textContent.trim().split(/\s+/);
    el.innerHTML = words.map((w, i) => `<span class="w" style="--i:${i}">${w}</span>`).join(' ');
  });

  // Scroll reveal
  const io = new IntersectionObserver((entries) => {
    entries.forEach((en) => {
      if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
    });
  }, { threshold: 0.15 });
  document.querySelectorAll('.reveal, .reveal-words').forEach((el, i) => {
    if (el.classList.contains('reveal')) el.style.transitionDelay = `${(i % 4) * 60}ms`;
    io.observe(el);
  });

  // Stat counters
  const fmt = (n, d) => n.toLocaleString('en-US', { minimumFractionDigits: d, maximumFractionDigits: d });
  document.querySelectorAll('[data-count]').forEach((el) => {
    if (reduce) return;
    const target = parseFloat(el.dataset.count);
    const d = parseInt(el.dataset.decimals || '0', 10);
    const suffix = el.dataset.suffix || '';
    const start = performance.now();
    const dur = 1600;
    const step = (t) => {
      const p = Math.min((t - start) / dur, 1);
      const eased = 1 - Math.pow(1 - p, 3);
      el.textContent = fmt(target * eased, d) + suffix;
      if (p < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  });

  // Pricing: screen multiplier
  const multipliers = { 1: 1, 2: 1.7, 3: 2.3 };
  document.querySelectorAll('.toggle__btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.toggle__btn').forEach((b) => {
        b.classList.toggle('is-active', b === btn);
        b.setAttribute('aria-pressed', String(b === btn));
      });
      const m = multipliers[btn.dataset.screens];
      document.querySelectorAll('.plan').forEach((plan) => {
        const amt = plan.querySelector('.plan__amount');
        const price = Math.round(parseFloat(plan.dataset.base) * m) - 0.01;
        amt.textContent = '$' + price.toFixed(2);
        amt.classList.remove('is-updating');
        void amt.offsetWidth;
        amt.classList.add('is-updating');
      });
    });
  });

  // Contact form (front-end only)
  const form = document.getElementById('contactForm');
  const status = document.getElementById('formStatus');
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const name = form.elements.name;
    const email = form.elements.email;
    let ok = true;
    [name, email].forEach((f) => {
      const valid = f.value.trim() && (f.type !== 'email' || /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.value));
      f.classList.toggle('is-invalid', !valid);
      if (!valid) ok = false;
    });
    if (!ok) { status.textContent = 'Please add your name and a valid email.'; return; }
    status.textContent = `Thanks ${name.value.trim().split(' ')[0]}! We'll email your trial details shortly.`;
    form.reset();
  });

  document.getElementById('year').textContent = new Date().getFullYear();
})();

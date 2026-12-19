(() => {
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Nav: glass state on scroll
  const nav = document.getElementById('nav');
  const hero = document.getElementById('heroFrame');
  const onScroll = () => {
    const y = window.scrollY;
    if (!nav.classList.contains('nav--solid')) nav.classList.toggle('is-scrolled', y > window.innerHeight * 0.6);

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
  const sections = links.filter((a) => a.getAttribute('href').startsWith('#')).map((a) => document.querySelector(a.getAttribute('href'))).filter(Boolean);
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

  // Pricing: device tabs
  const PRICES = {
    1: { '1m': 9, '3m': 29, '6m': 39, '12m': 49 },
    2: { '1m': 18, '3m': 50, '6m': 69, '12m': 89 },
    3: { '1m': 27, '3m': 75, '6m': 105, '12m': 135 },
    4: { '1m': 36, '3m': 99, '6m': 140, '12m': 180 },
    5: { '1m': 45, '3m': 120, '6m': 175, '12m': 225 },
  };
  let devices = 1;
  const tabsWrap = document.querySelector('.devtabs');
  if (tabsWrap) {
  const tabs = [...document.querySelectorAll('.devtabs__btn')];
  const bump = (el) => { el.classList.remove('is-updating'); void el.offsetWidth; el.classList.add('is-updating'); };
  const renderPlans = (n) => {
    devices = n;
    const p = PRICES[n];
    tabs.forEach((t, i) => {
      const on = Number(t.dataset.devices) === n;
      t.classList.toggle('is-active', on);
      t.setAttribute('aria-selected', String(on));
      if (on) tabsWrap.style.setProperty('--i', i);
    });
    document.querySelectorAll('.plan').forEach((plan) => {
      const months = Number(plan.dataset.months);
      const price = p[plan.dataset.plan];
      const amt = plan.querySelector('.plan__amount');
      const mo = plan.querySelector('.plan__monthly');
      const save = plan.querySelector('.plan__save');
      amt.textContent = price;
      mo.textContent = '$' + (price / months).toFixed(2) + '/mo';
      const pct = Math.round((1 - price / (p['1m'] * months)) * 100);
      save.hidden = pct <= 0;
      save.textContent = 'Save ' + pct + '%';
      plan.querySelector('.js-devices').textContent = n + (n === 1 ? ' Device' : ' Devices');
      bump(amt); bump(mo);
    });
  };
  tabs.forEach((t) => t.addEventListener('click', () => renderPlans(Number(t.dataset.devices))));
  tabsWrap.addEventListener('keydown', (e) => {
    if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
    const n = Math.min(5, Math.max(1, devices + (e.key === 'ArrowRight' ? 1 : -1)));
    renderPlans(n); tabs[n - 1].focus();
  });

  }

  // Plan CTA pre-fills the form
  document.querySelectorAll('.plan__cta').forEach((a) => {
    a.addEventListener('click', () => {
      const f = document.getElementById('contactForm');
      if (!f) return;
      f.elements.plan.value = a.dataset.planName;
      f.elements.devices.value = devices + (devices === 1 ? ' Device' : ' Devices');
    });
  });

  const postOrder = async (payload) => {
    const res = await fetch('/api/order', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify({ ...payload, page: location.pathname }),
    });
    const data = await res.json().catch(() => ({}));
    return { ok: res.ok && data.success !== false, data };
  };
  const doneMsg = (first, type) =>
    type === 'trial'
      ? `Thanks ${first}! Your free trial logins are on their way to your inbox. Check your spam folder if you don't see them in a few minutes.`
      : type === 'order'
        ? `Thanks ${first}! We got your order and will email you shortly with payment and activation details.`
        : `Thanks ${first}! We got your request and will send your trial logins very soon.`;

  // Homepage form: free trial is created automatically, paid plans go to our inbox
  const form = document.getElementById('contactForm');
  const status = document.getElementById('formStatus');
  if (form) form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const el = form.elements;
    let ok = true;
    [el.name, el.email].forEach((f) => {
      const valid = f.value.trim() && (f.type !== 'email' || /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.value.trim()));
      f.classList.toggle('is-invalid', !valid);
      if (!valid) ok = false;
    });
    status.classList.remove('is-ok');
    if (!ok) { status.textContent = 'Please add your name and a valid email.'; return; }
    const btn = form.querySelector('.form__submit');
    btn.disabled = true;
    status.textContent = 'Sending...';
    const first = el.name.value.trim().split(' ')[0];
    try {
      const { ok: sent, data } = await postOrder({
        name: el.name.value.trim(),
        email: el.email.value.trim(),
        device: el.device.value,
        devices: el.devices.value,
        plan: el.plan.value,
      });
      if (!sent) throw new Error(data.message || 'Request failed');
      status.classList.add('is-ok');
      status.textContent = doneMsg(first, data.type);
      form.reset();
    } catch (err) {
      status.textContent = err.message && err.message !== 'Request failed' ? err.message : 'Sorry, something went wrong. Please try again in a moment.';
    } finally {
      btn.disabled = false;
    }
  });

  // Free trial page: trial logins are created and emailed instantly
  const trial = document.getElementById('trialForm');
  const tStatus = document.getElementById('trialStatus');
  if (trial) trial.addEventListener('submit', async (e) => {
    e.preventDefault();
    const el = trial.elements;
    const checks = [
      [el.first_name, (v) => v.length > 0],
      [el.email, (v) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)],
      [el.phone, (v) => v.replace(/\D/g, '').length >= 6],
    ];
    let ok = true;
    checks.forEach(([f, test]) => {
      const valid = test(f.value.trim());
      f.classList.toggle('is-invalid', !valid);
      if (!valid) ok = false;
    });
    tStatus.classList.remove('is-ok');
    if (!ok) { tStatus.textContent = 'Please add your first name, a valid email and your WhatsApp number.'; return; }
    if (el._honey.value) return;
    const btn = trial.querySelector('.form__submit');
    btn.disabled = true;
    tStatus.textContent = 'Creating your trial...';
    const first = el.first_name.value.trim();
    const ccOpt = el.country_code.selectedOptions[0];
    try {
      const { ok: sent, data } = await postOrder({
        name: first,
        email: el.email.value.trim(),
        whatsapp: el.country_code.value + ' ' + el.phone.value.trim(),
        country: (ccOpt && ccOpt.dataset.country) || '',
        notes: el.notes.value.trim(),
        plan: 'Free 24h trial',
      });
      if (!sent) throw new Error(data.message || 'Request failed');
      tStatus.classList.add('is-ok');
      tStatus.textContent = doneMsg(first, data.type);
      trial.reset();
    } catch (err) {
      tStatus.textContent = err.message && err.message !== 'Request failed' ? err.message : 'Sorry, something went wrong. Please try again in a moment.';
    } finally {
      btn.disabled = false;
    }
  });

  const yearEl = document.getElementById('year');
  if (yearEl) yearEl.textContent = new Date().getFullYear();
})();

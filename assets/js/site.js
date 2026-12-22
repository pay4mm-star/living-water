// Living Water — small progressive enhancements (no dependencies)
(function () {
  var toggle = document.querySelector('.menu-toggle'), nav = document.getElementById('nav');
  var scrim = document.querySelector('.nav-scrim');
  function setNav(open) {
    if (!nav) return;
    nav.classList.toggle('open', open); toggle.setAttribute('aria-expanded', open);
    document.body.classList.toggle('nav-open', open);
    if (scrim) { if (open) { scrim.hidden = false; requestAnimationFrame(function () { scrim.classList.add('show'); }); } else { scrim.classList.remove('show'); setTimeout(function () { if (!nav.classList.contains('open')) scrim.hidden = true; }, 280); } }
    if (open) { var c = nav.querySelector('.nav-close'); if (c) c.focus({ preventScroll: true }); } else if (nav.contains(document.activeElement)) toggle.focus({ preventScroll: true });
  }
  if (toggle && nav) {
    toggle.addEventListener('click', function () { setNav(!nav.classList.contains('open')); });
    var nc = nav.querySelector('.nav-close'); if (nc) nc.addEventListener('click', function () { setNav(false); });
    if (scrim) scrim.addEventListener('click', function () { setNav(false); });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) setNav(false); });
    document.addEventListener('click', function (e) { if (nav.classList.contains('open') && !nav.contains(e.target) && !toggle.contains(e.target)) setNav(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('open')) setNav(false); });
    window.addEventListener('resize', function () { if (window.innerWidth > 1000 && nav.classList.contains('open')) setNav(false); });
    nav.querySelectorAll('.has-sub > button').forEach(function (b) { b.setAttribute('data-label', b.textContent.replace('▾', '').trim()); });
  }
  // only one dropdown open at a time (a clicked menu used to stay open while hovering another)
  var subs = Array.prototype.slice.call(document.querySelectorAll('.has-sub'));
  function closeOthers(keep) {
    subs.forEach(function (li) {
      if (li === keep) return;
      li.classList.remove('open');
      var bt = li.querySelector(':scope > button'); if (bt) bt.setAttribute('aria-expanded', 'false');
      if (li.contains(document.activeElement)) document.activeElement.blur();
    });
  }
  subs.forEach(function (li) {
    var b = li.querySelector(':scope > button');
    if (b) b.addEventListener('click', function () {
      closeOthers(li);
      var open = li.classList.toggle('open'); b.setAttribute('aria-expanded', open);
    });
    li.addEventListener('mouseenter', function () { if (window.innerWidth > 1000) closeOthers(li); });
    li.addEventListener('mouseleave', function () {
      if (window.innerWidth > 1000) { li.classList.remove('open'); if (b) b.setAttribute('aria-expanded', 'false'); if (li.contains(document.activeElement)) document.activeElement.blur(); }
    });
    li.addEventListener('focusin', function () { closeOthers(li); });
  });
  document.addEventListener('click', function (e) { if (!e.target.closest('.has-sub')) closeOthers(null); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeOthers(null); });
  // before/after sliders
  document.querySelectorAll('.ba').forEach(function (ba) {
    var r = ba.querySelector('input'), a = ba.querySelector('.after'), bar = ba.querySelector('.bar');
    function set() { a.style.clipPath = 'inset(0 0 0 ' + r.value + '%)'; var w = ba.clientWidth, x = w * r.value / 100; bar.style.left = '0'; bar.style.transform = 'translateX(' + x + 'px)'; var lb = ba.querySelector('.lbl.b'), la = ba.querySelector('.lbl.a'); if (ba.classList.contains('hero2-ba') && lb && la) { if (window.innerWidth <= 860) { lb.style.transform = la.style.transform = ''; return; } lb.style.transform = 'translateX(' + Math.max(8, Math.min(x - 150, w - 300)) + 'px)'; la.style.transform = 'translateX(' + Math.max(8, Math.min(x + 36, w - 150)) + 'px)'; } }
    r.addEventListener('input', set); set(); window.addEventListener('resize', set);
    // banner slider teaser: sweep left then back to the start position (3 s total), once after load
    if (ba.closest('.hero2') && !(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches)) {
      var start = +r.value, low = 8, dur = 3000, stop = false, t0;
      ['pointerdown', 'touchstart', 'keydown'].forEach(function (e) { ba.addEventListener(e, function () { stop = true; }, { passive: true }); });
      var ease = function (x) { return x < .5 ? 2 * x * x : 1 - Math.pow(-2 * x + 2, 2) / 2; };
      var step = function (now) {
        if (stop) return; if (!t0) t0 = now;
        var k = Math.min((now - t0) / dur, 1), half = k < .5 ? ease(k * 2) : ease((1 - k) * 2);
        r.value = (start + (low - start) * half).toFixed(1); set();
        if (k < 1) requestAnimationFrame(step); else { r.value = start; set(); }
      };
      var go = function () { setTimeout(function () { requestAnimationFrame(step); }, 400); };
      if (document.readyState === 'complete') go(); else window.addEventListener('load', go);
    }
  });
  // lightbox
  var lb = document.querySelector('.lightbox');
  if (lb) {
    var img = lb.querySelector('img'), cap = lb.querySelector('p');
    document.querySelectorAll('.masonry img').forEach(function (el) {
      el.addEventListener('click', function () {
        img.src = el.dataset.full || el.currentSrc; img.alt = el.alt; cap.textContent = el.alt; lb.classList.add('open');
      });
    });
    lb.addEventListener('click', function (e) { if (e.target !== img) lb.classList.remove('open'); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') lb.classList.remove('open'); });
  }
  var y = document.getElementById('year'); if (y) y.textContent = new Date().getFullYear();
})();
// preselect service on contact form from ?service=
(function () {
  var p = new URLSearchParams(location.search).get('service'), sel = document.getElementById('sv');
  if (p && sel) { [].forEach.call(sel.options, function (o) { if (o.text.toLowerCase().indexOf(p.toLowerCase()) === 0) sel.value = o.value || o.text; }); }
})();
// gallery / projects filters
(function () {
  document.querySelectorAll('.filters').forEach(function (bar) {
    var grid = (bar.closest('section') || document).querySelector('.filterable'); if (!grid) return;
    var items = grid.querySelectorAll('[data-cat]');
    function apply(f) {
      bar.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.filter === f); });
      items.forEach(function (it) { it.hidden = !(f === 'all' || (' ' + it.dataset.cat + ' ').indexOf(' ' + f + ' ') > -1); });
      // hide filter buttons with no matches
    }
    bar.querySelectorAll('button').forEach(function (b) {
      var f = b.dataset.filter;
      var tp = document.getElementById('more-tiles'), cn = tp ? JSON.parse(tp.dataset.counts || '{}') : {};
      if (f !== 'all' && !grid.querySelector('[data-cat~="' + f + '"]') && !cn[f]) b.style.display = 'none';
      b.addEventListener('click', function () { apply(f); history.replaceState(null, '', f === 'all' ? location.pathname : '#' + f); });
    });
    var h = location.hash.slice(1); if (h && bar.querySelector('[data-filter="' + h + '"]')) apply(h);
  });
  // play only one video at a time
  document.addEventListener('play', function (e) { document.querySelectorAll('video').forEach(function (v) { if (v !== e.target) v.pause(); }); }, true);
})();
// gallery v2: filters + paging + counts + media viewer
(function () {
  var grid = document.querySelector('.tiles.filterable');
  if (!grid) return;
  var page = +grid.dataset.page || 24, shown = page, btn = document.querySelector('.load-more'), count = document.querySelector('.gcount');
  var holder = document.getElementById('more-tiles'), loaded = !holder, loading = null;
  var counts = holder ? JSON.parse(holder.dataset.counts || '{}') : {};
  function loadAll() {
    if (loaded) return Promise.resolve();
    if (!loading) loading = fetch(holder.dataset.src).then(function (r) { return r.text(); }).then(function (h) {
      grid.insertAdjacentHTML('beforeend', h); loaded = true; tiles = [].slice.call(grid.querySelectorAll('.tile')); bindSliders(grid);
    });
    return loading;
  }
  function bindSliders(root) {
    root.querySelectorAll('.ba').forEach(function (ba) {
      if (ba.dataset.bound) return; ba.dataset.bound = 1;
      var r = ba.querySelector('input'), a = ba.querySelector('.after'), bar = ba.querySelector('.bar');
      function set() { a.style.clipPath = 'inset(0 0 0 ' + r.value + '%)'; var w = ba.clientWidth, x = w * r.value / 100; bar.style.left = '0'; bar.style.transform = 'translateX(' + x + 'px)'; var lb = ba.querySelector('.lbl.b'), la = ba.querySelector('.lbl.a'); if (ba.classList.contains('hero2-ba') && lb && la) { if (window.innerWidth <= 860) { lb.style.transform = la.style.transform = ''; return; } lb.style.transform = 'translateX(' + Math.max(8, Math.min(x - 150, w - 300)) + 'px)'; la.style.transform = 'translateX(' + Math.max(8, Math.min(x + 36, w - 150)) + 'px)'; } }
      r.addEventListener('input', set); set();
    });
  }
  var tiles = [].slice.call(grid.querySelectorAll('.tile'));
  bindSliders(grid);
  function current() { var b = document.querySelector('.filters [aria-pressed=true]'); return b ? b.dataset.filter : 'all'; }
  function refresh() {
    var f = current(), n = 0;
    if (!loaded && (f !== 'all' || shown > page)) { loadAll().then(refresh); }
    tiles.forEach(function (t) {
      var m = f === 'all' || (' ' + t.dataset.cat + ' ').indexOf(' ' + f + ' ') > -1;
      if (m) n++;
      t.hidden = !m || n > shown;
    });
    var total = loaded ? n : (counts[f] || n);
    if (btn) btn.parentElement.style.display = (total > shown) ? '' : 'none';
    if (count) count.textContent = 'Showing ' + Math.min(n, shown) + ' of ' + total;
  }
  document.querySelectorAll('.filters button').forEach(function (b) { b.addEventListener('click', function () { shown = page; setTimeout(refresh, 0); }); });
  if (btn) btn.addEventListener('click', function () { shown += page; refresh(); });
  setTimeout(refresh, 0);
  // viewer
  var v = document.querySelector('.viewer'); if (!v) return;
  var stage = v.querySelector('.v-stage'), cap = v.querySelector('.v-cap'), list = [], idx = 0, last;
  function items() { if (!loaded) loadAll().then(refresh); return tiles.filter(function (t) { return !t.hidden && t.querySelector('.zoom,.play'); }); }
  function show(i) {
    list = items(); if (!list.length) return; idx = (i + list.length) % list.length;
    var t = list[idx], z = t.querySelector('.zoom'), p = t.querySelector('.play');
    stage.innerHTML = '';
    if (p) { var vid = document.createElement('video'); vid.controls = true; vid.autoplay = true; vid.playsInline = true; vid.poster = p.dataset.poster; vid.src = p.dataset.video; stage.appendChild(vid); }
    else { var im = document.createElement('img'); im.src = z.dataset.full; im.alt = z.querySelector('img').alt; stage.appendChild(im); }
    cap.textContent = t.querySelector('.t').textContent;
  }
  function open(t) { last = document.activeElement; list = items(); show(list.indexOf(t)); v.hidden = false; document.body.style.overflow = 'hidden'; v.querySelector('.v-close').focus(); }
  function close() { v.hidden = true; stage.innerHTML = ''; document.body.style.overflow = ''; if (last) last.focus(); }
  grid.addEventListener('click', function (e) { var b = e.target.closest('.zoom,.play'); if (b) { e.preventDefault(); open(b.closest('.tile')); } });
  v.querySelector('.v-close').addEventListener('click', close);
  v.querySelector('.v-prev').addEventListener('click', function () { show(idx - 1); });
  v.querySelector('.v-next').addEventListener('click', function () { show(idx + 1); });
  v.addEventListener('click', function (e) { if (e.target === v) close(); });
  document.addEventListener('keydown', function (e) { if (v.hidden) return; if (e.key === 'Escape') close(); if (e.key === 'ArrowLeft') show(idx - 1); if (e.key === 'ArrowRight') show(idx + 1); });
})();

// ---- analytics events (GA4; no-ops when gtag isn't loaded) ----
(function () {
  function ev(name, p) { if (window.gtag) gtag('event', name, p || {}); }
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a'); if (!a) return;
    var h = a.getAttribute('href') || '';
    if (h.indexOf('tel:') === 0) ev('phone_call_click', { phone_number: h.slice(4), link_location: a.closest('.mobile-bar') ? 'mobile_bar' : a.closest('header,footer,.topbar,.cta-bar') ? 'site_chrome' : 'page' });
    else if (h.indexOf('mailto:') === 0) ev('email_click', { link_location: location.pathname });
    else if (/g\.page\/r\/.+\/review/.test(h)) ev('review_link_click');
    else if (/maps\.google|google\.com\/maps/.test(h)) ev('map_click');
    else if (/\/contact\/#quote/.test(h)) ev('quote_cta_click', { link_text: (a.textContent || '').trim().slice(0, 60), page_path: location.pathname });
  }, true);
  document.addEventListener('submit', function (e) {
    var f = e.target; if (!f || !f.matches('form')) return;
    var s = f.querySelector('[name=service]');
    var svc = s ? s.value : '';
    ev('quote_form_submit', { form_id: f.id || 'quote', service: svc });
    try { sessionStorage.setItem('lw_lead', JSON.stringify({ service: svc, from: location.pathname })); } catch (x) {}
  }, true);
  // confirmed lead: the form service redirects to /thank-you/ only after a successful submission
  if (/^\/thank-you\/?$/.test(location.pathname)) {
    var d = null;
    try { d = JSON.parse(sessionStorage.getItem('lw_lead') || 'null'); sessionStorage.removeItem('lw_lead'); } catch (x) {}
    var done = false;
    try { done = sessionStorage.getItem('lw_lead_done') === '1'; } catch (x) {}
    if (!done || d) {
      ev('generate_lead', { form_id: 'quote', service: d ? d.service : '', form_page: d ? d.from : '', currency: 'CAD', value: 1 });
      try { sessionStorage.setItem('lw_lead_done', '1'); } catch (x) {}
    }
  }
  document.addEventListener('click', function (e) {
    var p = e.target.closest && e.target.closest('.tile .play'); if (p) ev('gallery_video_open');
  }, true);
})();

// click-to-load Google Map (keeps contact page fast and third-party free until requested)
document.querySelectorAll('.map-load').forEach(function (b) {
  b.addEventListener('click', function () {
    var f = document.createElement('iframe');
    f.src = b.dataset.src; f.title = 'Living Water Pressure Wash Services on Google Maps'; f.loading = 'lazy'; f.allowFullscreen = true;
    f.referrerPolicy = 'no-referrer-when-downgrade';
    b.replaceWith(f); if (window.gtag) gtag('event', 'map_open');
  });
});

// hero video: load only on wide screens, no reduced-motion, no data-saver
(function () {
  var v = document.querySelector('.hero-video[data-src]');
  if (!v) return;
  var c = navigator.connection || {};
  if (!window.matchMedia('(min-width:701px)').matches || window.matchMedia('(prefers-reduced-motion:reduce)').matches || c.saveData) return;
  v.src = v.dataset.src;
  v.addEventListener('playing', function () { v.classList.add('on'); });
  var p = v.play(); if (p && p.catch) p.catch(function () {});
})();

document.addEventListener('click', function (e) { if (e.target.closest('[data-wa]') && window.gtag) gtag('event', 'whatsapp_click'); });
// guides hub: filter chips, search and sort
(function () {
  var bar = document.querySelector('.guidebar'); if (!bar) return;
  var grid = document.querySelector('.guide-grid'), cards = [].slice.call(grid.querySelectorAll('.gcard'));
  var q = document.getElementById('gq'), sort = document.getElementById('gsort'), count = bar.querySelector('.gcount'), none = document.querySelector('.gnone');
  var cat = 'all';
  function run() {
    var t = (q.value || '').trim().toLowerCase(), n = 0;
    cards.forEach(function (c) { var ok = (cat === 'all' || c.dataset.cat === cat) && (!t || c.dataset.text.indexOf(t) > -1); c.hidden = !ok; if (ok) n++; });
    var s = sort.value;
    cards.slice().sort(function (a, b) { return s === 'az' ? a.dataset.title.localeCompare(b.dataset.title) : (s === 'old' ? a.dataset.date.localeCompare(b.dataset.date) : b.dataset.date.localeCompare(a.dataset.date)); }).forEach(function (c) { grid.appendChild(c); });
    count.textContent = n === cards.length ? 'Showing all ' + n + ' guides' : 'Showing ' + n + ' of ' + cards.length + ' guides';
    none.hidden = n > 0;
  }
  bar.querySelectorAll('[data-gf]').forEach(function (b) {
    b.addEventListener('click', function () {
      cat = b.dataset.gf; bar.querySelectorAll('[data-gf]').forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
      history.replaceState(null, '', cat === 'all' ? location.pathname : '#' + cat); run();
      var top = grid.getBoundingClientRect().top + scrollY - bar.offsetHeight - 90; if (scrollY > top) scrollTo({ top: top, behavior: 'smooth' });
    });
  });
  q.addEventListener('input', run); sort.addEventListener('change', run);
  var h = location.hash.slice(1), hb = h && bar.querySelector('[data-gf="' + h + '"]'); if (hb) hb.click();
})();

// before/after sliders: drag anywhere on the image with a finger or mouse (works for sliders added later too)
(function () {
  var cur = null, startX = 0, startY = 0, dragging = false;
  function move(e) {
    var r = cur.querySelector('input[type=range]'); if (!r) return;
    var b = cur.getBoundingClientRect(), pct = (e.clientX - b.left) / b.width * 100;
    var min = +r.min || 0, max = r.max === '' ? 100 : +r.max;
    r.value = Math.max(min, Math.min(max, pct));
    r.dispatchEvent(new Event('input', { bubbles: true }));
  }
  document.addEventListener('pointerdown', function (e) {
    if (e.button > 0) return;
    var ba = e.target.closest && e.target.closest('.ba'); if (!ba || e.target.closest('a,button')) return;
    cur = ba; startX = e.clientX; startY = e.clientY; dragging = e.pointerType === 'mouse';
    if (dragging) { move(e); e.preventDefault(); }
    try { ba.setPointerCapture(e.pointerId); } catch (_) {}
  });
  document.addEventListener('pointermove', function (e) {
    if (!cur) return;
    if (!dragging) { var dx = Math.abs(e.clientX - startX), dy = Math.abs(e.clientY - startY); if (dx < 4 && dy < 4) return; if (dy > dx) { cur = null; return; } dragging = true; }
    move(e);
  });
  function end(e) { if (cur && !dragging && e.type === 'pointerup') move(e); cur = null; dragging = false; }
  document.addEventListener('pointerup', end); document.addEventListener('pointercancel', function () { cur = null; dragging = false; });
})();
// wide tables that scroll sideways on phones: make them keyboard-scrollable
(function () { function f() { document.querySelectorAll('.prose table').forEach(function (t) { if (t.scrollWidth > t.clientWidth + 1) { t.tabIndex = 0; if (!t.getAttribute('aria-label')) { var c = t.querySelector('caption, th'); t.setAttribute('aria-label', c ? 'Table: ' + c.textContent.trim().slice(0, 60) : 'Table'); } } }); } if (document.readyState !== 'loading') f(); else document.addEventListener('DOMContentLoaded', f); })();
// quote forms: email OR phone is enough (whichever the visitor prefers)
(function () {
  document.querySelectorAll('form').forEach(function (f) {
    var fs = f.querySelectorAll('[data-either]'); if (fs.length < 2) return;
    var msg = 'Please add an email or a phone number so we can send your quote.';
    function check() { var any = [].some.call(fs, function (i) { return i.value.trim() !== ''; }); fs.forEach(function (i, k) { i.setCustomValidity(any || k > 0 ? '' : msg); }); }
    fs.forEach(function (i) { i.addEventListener('input', check); }); check();
  });
})();

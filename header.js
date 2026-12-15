/* Концепт шапки enterno.io: меню, поиск по сайту, мобильное меню. Без зависимостей. */
(function () {
  'use strict';
  var L = document.documentElement.lang === 'en' ? 'en' : 'ru';
  var S = window.ENT_I18N[L];
  var TOOLS = (window.ENT_TOOLS || {})[L] || [];
  var hdr = document.querySelector('.hdr');
  var desktop = window.matchMedia('(min-width:1024px)');

  /* ── выпадающие панели (кнопка-раскрывашка, а не role=menu) ── */
  var openBtn = null;
  function panelOf(btn) { return document.getElementById(btn.getAttribute('aria-controls')); }
  function closePanel(focusBack) {
    if (!openBtn) return;
    openBtn.setAttribute('aria-expanded', 'false');
    panelOf(openBtn).hidden = true;
    if (focusBack) openBtn.focus();
    openBtn = null;
  }
  function openPanel(btn) {
    if (openBtn === btn) return;
    closePanel(false);
    openBtn = btn;
    btn.setAttribute('aria-expanded', 'true');
    panelOf(btn).hidden = false;
  }
  document.querySelectorAll('.nav__btn').forEach(function (btn) {
    btn.addEventListener('click', function () {
      if (openBtn === btn) closePanel(false); else openPanel(btn);
    });
    btn.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') {
        e.preventDefault(); openPanel(btn);
        var f = panelOf(btn).querySelector('a,button'); if (f) f.focus();
      }
    });
  });
  document.addEventListener('click', function (e) {
    if (openBtn && !e.target.closest('.panel') && !e.target.closest('.nav__btn')) closePanel(false);
    if (acctOpen && !e.target.closest('.acct')) toggleAcct(false);
  });
  document.addEventListener('focusin', function (e) {
    if (openBtn && !e.target.closest('.panel') && e.target !== openBtn) closePanel(false);
  });

  /* ── инструменты: категория → список ── */
  var cats = document.querySelector('.cats');
  var tlist = document.querySelector('.tlist');
  function renderCat(i) {
    var c = TOOLS[i]; if (!c) return;
    cats.querySelectorAll('.cat').forEach(function (b, k) { b.setAttribute('aria-selected', k === i ? 'true' : 'false'); b.tabIndex = k === i ? 0 : -1; });
    tlist.innerHTML = '';
    tlist.setAttribute('aria-label', c.name);
    c.items.forEach(function (it) {
      var a = document.createElement('a'); a.href = 'https://enterno.io' + it.h; a.textContent = it.t; tlist.appendChild(a);
    });
  }
  if (cats) {
    TOOLS.forEach(function (c, i) {
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'cat'; b.setAttribute('role', 'tab'); b.id = 'cat-' + i;
      b.setAttribute('aria-controls', 'tlist');
      b.innerHTML = '<span></span><em>' + c.items.length + '</em>';
      b.firstChild.textContent = c.name;
      b.addEventListener('click', function () { renderCat(i); });
      b.addEventListener('mouseenter', function () { if (desktop.matches) renderCat(i); });
      b.addEventListener('keydown', function (e) {
        var n = TOOLS.length, k = null;
        if (e.key === 'ArrowDown') k = (i + 1) % n; else if (e.key === 'ArrowUp') k = (i - 1 + n) % n;
        else if (e.key === 'ArrowRight') { e.preventDefault(); var a = tlist.querySelector('a'); if (a) a.focus(); return; }
        if (k !== null) { e.preventDefault(); renderCat(k); cats.children[k].focus(); }
      });
      cats.appendChild(b);
    });
    renderCat(0);
    var total = TOOLS.reduce(function (s, c) { return s + c.items.length; }, 0);
    document.querySelectorAll('[data-tools-total]').forEach(function (el) { el.textContent = total; });
  }

  /* мобильное меню: инструменты по категориям */
  var dTools = document.getElementById('d-tools');
  if (dTools) {
    var allLi = dTools.lastElementChild;
    TOOLS.forEach(function (c) {
      var h = document.createElement('li'); h.className = 'd-sub'; h.textContent = c.name; dTools.insertBefore(h, allLi);
      c.items.forEach(function (it) {
        var li = document.createElement('li'), a = document.createElement('a');
        a.href = 'https://enterno.io' + it.h; a.textContent = it.t; li.appendChild(a); dTools.insertBefore(li, allLi);
      });
    });
  }

  /* ── меню аккаунта ── */
  var acctOpen = false;
  var acctBtn = document.querySelector('.acct__btn');
  var acctMenu = document.getElementById('acct-menu');
  function toggleAcct(v) {
    acctOpen = v; acctBtn.setAttribute('aria-expanded', v ? 'true' : 'false'); acctMenu.hidden = !v;
    if (v) { var f = acctMenu.querySelector('a'); if (f) f.focus(); }
  }
  if (acctBtn) acctBtn.addEventListener('click', function () { toggleAcct(!acctOpen); });

  /* ── поиск по сайту ── */
  var idx = [];
  function add(group, t, h, icon, hint) { idx.push({ g: group, t: t, h: h, i: icon, k: hint || '' }); }
  S.actions.forEach(function (x) { add(S.grpAct, x[0], x[1], x[2], x[3]); });
  document.querySelectorAll('[data-idx]').forEach(function (a) {
    add(a.getAttribute('data-idx'), (a.querySelector('b') || a).textContent.trim(), a.getAttribute('href'), a.getAttribute('data-icon') || 'file', a.getAttribute('data-hint'));
  });
  TOOLS.forEach(function (c) { c.items.forEach(function (it) { add(S.grpTools, it.t, 'https://enterno.io' + it.h, 'tool', c.name); }); });

  var cmd = document.getElementById('cmd');
  var input = document.getElementById('cmd-input');
  var list = document.getElementById('cmd-list');
  var opts = [], sel = 0, lastFocus = null;
  function norm(s) { return s.toLowerCase().replace(/ё/g, 'е'); }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function hl(t, q) {
    if (!q) return esc(t);
    var i = norm(t).indexOf(q); if (i < 0) return esc(t);
    return esc(t.slice(0, i)) + '<mark>' + esc(t.slice(i, i + q.length)) + '</mark>' + esc(t.slice(i + q.length));
  }
  function isDomain(q) { return /^(https?:\/\/)?[a-z0-9а-я-]+(\.[a-z0-9а-я-]+)+(\/\S*)?$/i.test(q); }
  function render() {
    var raw = input.value.trim(), q = norm(raw), res = [];
    if (raw && isDomain(raw)) {
      var host = raw.replace(/^https?:\/\//, '').split('/')[0];
      // ?url= сейчас подхватывает только /health (health.php); SSL и DNS адрес из ссылки не берут
      res.push({ g: S.grpCheck, t: S.chkHealth.replace('%s', host), h: 'https://enterno.io' + (L === 'en' ? '/en/' : '/') + 'health?url=' + encodeURIComponent(host), i: 'play', k: 'Health Score' });
    }
    if (!q) res = res.concat(idx.filter(function (x) { return x.g === S.grpAct; }), S.popular.map(function (p) {
      var f = idx.find(function (x) { return x.t === p; }); return f && { g: S.grpPop, t: f.t, h: f.h, i: f.i, k: f.k };
    }).filter(Boolean));
    else {
      var words = q.split(/\s+/);
      var inTitle = function (x) { var t = norm(x.t); return words.every(function (w) { return t.indexOf(w) >= 0; }); };
      var byTitle = idx.filter(inTitle);
      byTitle.sort(function (a, b) { return (norm(a.t).indexOf(q) === 0 ? 0 : 1) - (norm(b.t).indexOf(q) === 0 ? 0 : 1); });
      // совпадение только по категории — в конце и не больше 5, чтобы «dns» не выводил весь раздел
      var byHint = idx.filter(function (x) { return !inTitle(x) && words.every(function (w) { return norm(x.t + ' ' + x.k).indexOf(w) >= 0; }); }).slice(0, 5);
      res = res.concat(byTitle.slice(0, 40), byHint);
    }
    list.innerHTML = ''; opts = []; sel = 0;
    if (!res.length) {
      list.innerHTML = '<div class="cmd__empty" role="status">' + S.none.replace('%s', esc(raw)) + '</div>';
      input.setAttribute('aria-activedescendant', ''); return;
    }
    var g = null;
    res.forEach(function (r, n) {
      if (r.g !== g) { g = r.g; var h = document.createElement('div'); h.className = 'cmd__grp'; h.setAttribute('role', 'presentation'); h.textContent = g; list.appendChild(h); }
      var o = document.createElement('a');
      o.className = 'cmd__opt'; o.id = 'opt-' + n; o.href = r.h; o.setAttribute('role', 'option'); o.tabIndex = -1;
      o.innerHTML = '<svg class="ico" aria-hidden="true"><use href="#i-' + r.i + '"></use></svg><span>' + hl(r.t, q) + '</span>' + (r.k ? '<small>' + esc(r.k) + '</small>' : '');
      o.addEventListener('mousemove', function () { select(n); });
      list.appendChild(o); opts.push(o);
    });
    select(0);
  }
  function select(n) {
    if (!opts.length) return;
    opts[sel] && opts[sel].setAttribute('aria-selected', 'false');
    sel = (n + opts.length) % opts.length;
    opts[sel].setAttribute('aria-selected', 'true');
    input.setAttribute('aria-activedescendant', opts[sel].id);
    opts[sel].scrollIntoView({ block: 'nearest' });
  }
  function openCmd() {
    closePanel(false); closeDrawer(false);
    lastFocus = document.activeElement; cmd.hidden = false; document.body.classList.add('lock');
    input.value = ''; render(); input.focus();
  }
  function closeCmd() {
    cmd.hidden = true; document.body.classList.remove('lock');
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }
  input.addEventListener('input', render);
  input.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowDown') { e.preventDefault(); select(sel + 1); }
    else if (e.key === 'ArrowUp') { e.preventDefault(); select(sel - 1); }
    else if (e.key === 'Enter' && opts[sel]) { e.preventDefault(); opts[sel].click(); }
  });
  cmd.addEventListener('click', function (e) { if (e.target === cmd) closeCmd(); });
  cmd.addEventListener('keydown', function (e) { if (e.key === 'Tab') { e.preventDefault(); input.focus(); } });
  document.querySelectorAll('[data-cmd-open]').forEach(function (b) { b.addEventListener('click', openCmd); });

  /* ── мобильное меню ── */
  var drawer = document.getElementById('drawer');
  var burger = document.getElementById('burger');
  function closeDrawer(focusBack) {
    if (drawer.hidden) return;
    drawer.hidden = true; burger.setAttribute('aria-expanded', 'false'); burger.setAttribute('aria-label', S.menuOpen);
    burger.querySelector('use').setAttribute('href', '#i-menu');
    document.body.classList.remove('lock'); if (focusBack) burger.focus();
  }
  burger.addEventListener('click', function () {
    if (!drawer.hidden) { closeDrawer(false); return; }
    drawer.hidden = false; burger.setAttribute('aria-expanded', 'true'); burger.setAttribute('aria-label', S.menuClose);
    burger.querySelector('use').setAttribute('href', '#i-x');
    document.body.classList.add('lock');
  });
  drawer.querySelectorAll('.d-sec>button').forEach(function (b) {
    b.addEventListener('click', function () {
      var on = b.getAttribute('aria-expanded') !== 'true';
      b.setAttribute('aria-expanded', on ? 'true' : 'false');
      document.getElementById(b.getAttribute('aria-controls')).hidden = !on;
    });
  });
  desktop.addEventListener('change', function (e) { if (e.matches) closeDrawer(false); else closePanel(false); });

  /* ── клавиатура ── */
  document.addEventListener('keydown', function (e) {
    var typing = /^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName) || e.target.isContentEditable;
    if ((e.key === 'k' || e.key === 'K' || e.key === 'л' || e.key === 'Л') && (e.ctrlKey || e.metaKey)) { e.preventDefault(); cmd.hidden ? openCmd() : closeCmd(); return; }
    if (e.key === '/' && !typing && cmd.hidden) { e.preventDefault(); openCmd(); return; }
    if (e.key === 'Escape') {
      if (!cmd.hidden) closeCmd();
      else if (openBtn) closePanel(true);
      else if (acctOpen) { toggleAcct(false); acctBtn.focus(); }
      else if (!drawer.hidden) closeDrawer(true);
    }
  });

  /* ── прототип: гость или вошедший ── */
  document.querySelectorAll('[data-set-auth]').forEach(function (b) {
    b.addEventListener('click', function () {
      var v = b.getAttribute('data-set-auth');
      document.body.setAttribute('data-auth', v);
      document.querySelectorAll('[data-set-auth]').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
    });
  });
  hdr && (hdr.dataset.ready = '1');
})();

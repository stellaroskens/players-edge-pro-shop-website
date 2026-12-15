/* Players Edge Pro Shop: shared behaviour for both design directions.
   No dependencies. Everything degrades to plain, readable HTML without JavaScript. */
(function () {
  'use strict';
  var d = document;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- mobile menu ---------- */
  var toggle = d.querySelector('.nav-toggle');
  var panel = d.getElementById('nav-panel');
  function setMenu(open) {
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    d.body.classList.toggle('nav-open', open);
    panel.hidden = !open;
    if (open) { var first = panel.querySelector('a'); if (first) first.focus(); }
  }
  if (toggle && panel) {
    toggle.addEventListener('click', function () { setMenu(toggle.getAttribute('aria-expanded') !== 'true'); });
    d.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && d.body.classList.contains('nav-open')) { setMenu(false); toggle.focus(); }
    });
    panel.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
    window.addEventListener('resize', function () { if (window.innerWidth > 1180 && d.body.classList.contains('nav-open')) setMenu(false); });
  }

  /* ---------- header border once the page scrolls ---------- */
  var header = d.querySelector('.site-header');
  function onScroll() { if (header) header.classList.toggle('scrolled', window.scrollY > 8); }
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  /* ---------- reveal on scroll ---------- */
  var reveals = [].slice.call(d.querySelectorAll('[data-reveal]'));
  if (reduce || !('IntersectionObserver' in window)) {
    reveals.forEach(function (el) { el.classList.add('is-in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
    reveals.forEach(function (el) { io.observe(el); });
  }

  /* ---------- open now / next opening (shop time: America/Los_Angeles) ---------- */
  // minutes after midnight; 'appt' = by appointment; null = closed
  var HOURS = { 0: null, 1: [[780, 930], [990, 1140]], 2: 'appt', 3: [[780, 930], [990, 1080]],
                4: [[840, 960], [1020, 1080]], 5: [[720, 930], [990, 1140]], 6: 'appt' };
  var DAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  function fmt(m) {
    var h = Math.floor(m / 60), mm = m % 60, ap = h >= 12 ? 'pm' : 'am';
    h = h % 12 || 12;
    return h + (mm ? ':' + (mm < 10 ? '0' : '') + mm : '') + ' ' + ap;
  }
  function shopNow() {
    try {
      var parts = new Intl.DateTimeFormat('en-US', { timeZone: 'America/Los_Angeles', weekday: 'short',
        hour: 'numeric', minute: 'numeric', hourCycle: 'h23' }).formatToParts(new Date());
      var o = {}; parts.forEach(function (p) { o[p.type] = p.value; });
      var day = { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 }[o.weekday];
      return { day: day, min: (parseInt(o.hour, 10) % 24) * 60 + parseInt(o.minute, 10) };
    } catch (e) {
      var n = new Date(); return { day: n.getDay(), min: n.getHours() * 60 + n.getMinutes() };
    }
  }
  function status() {
    var n = shopNow(), today = HOURS[n.day];
    if (Array.isArray(today)) {
      for (var i = 0; i < today.length; i++) {
        if (n.min >= today[i][0] && n.min < today[i][1]) return { open: true, text: 'Open now · until ' + fmt(today[i][1]) };
        if (n.min < today[i][0]) return { open: false, text: (i === 0 ? 'Opens today at ' : 'Back today at ') + fmt(today[i][0]) };
      }
    } else if (today === 'appt' && n.min < 18 * 60) {
      return { open: false, text: 'By appointment today · call to book' };
    }
    for (var k = 1; k <= 7; k++) {
      var dd = (n.day + k) % 7, t = HOURS[dd];
      if (Array.isArray(t)) return { open: false, text: 'Opens ' + (k === 1 ? 'tomorrow' : DAYS[dd]) + ' at ' + fmt(t[0][0]) };
    }
    return { open: false, text: 'Call for hours' };
  }
  var st = status(), now = shopNow();
  d.querySelectorAll('[data-open-status]').forEach(function (el) {
    el.textContent = st.text;
    var pill = el.closest('.status'); if (pill) pill.classList.toggle('is-open', st.open);
  });
  d.querySelectorAll('[data-day="' + now.day + '"]').forEach(function (row) {
    row.classList.add('is-today');
    var tag = row.querySelector('.today-tag'); if (tag) tag.hidden = false;
  });

  /* ---------- Starter Set builder ---------- */
  d.querySelectorAll('[data-builder]').forEach(function (b) {
    var hours = 0;
    var out = b.querySelector('[data-hours]'), sum = b.querySelector('[data-summary]'), link = b.querySelector('[data-request]');
    var boxes = [].slice.call(b.querySelectorAll('input[type="checkbox"][data-have]'));
    var dec = b.querySelector('[data-act="dec"]');
    function render() {
      var have = boxes.filter(function (x) { return x.checked; }).map(function (x) { return x.getAttribute('data-have'); });
      var items = 6 - have.length;
      out.textContent = hours === 0 ? 'None yet' : (hours === 1 ? '1 extra hour' : hours + ' extra hours');
      sum.textContent = 'Starter Set, ' + items + ' items' + (hours ? ' + ' + hours + (hours === 1 ? ' extra hour' : ' extra hours') + ' with Aaron' : '');
      if (dec) dec.disabled = hours === 0;
      if (link) {
        var q = 'need=starter&hours=' + hours + (have.length ? '&have=' + have.join(',') : '');
        link.href = link.getAttribute('data-base') + '?' + q + '#book';
      }
      b.querySelectorAll('[data-item]').forEach(function (it) {
        var outItem = have.indexOf(it.getAttribute('data-item')) > -1;
        it.classList.toggle('is-out', outItem);
      });
    }
    b.querySelectorAll('[data-act]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        hours = btn.getAttribute('data-act') === 'inc' ? Math.min(10, hours + 1) : Math.max(0, hours - 1);
        render();
      });
    });
    boxes.forEach(function (x) { x.addEventListener('change', render); });
    render();
  });

  /* ---------- booking form: pre-fill from the builder / service links ---------- */
  var form = d.querySelector('form[data-booking]');
  if (form) {
    var q = new URLSearchParams(window.location.search);
    var need = q.get('need');
    if (need) {
      var radio = form.querySelector('input[name="need"][value="' + need + '"]');
      if (radio) radio.checked = true;
    }
    if (need === 'starter') {
      var hrs = parseInt(q.get('hours') || '0', 10) || 0;
      var have = (q.get('have') || '').split(',').filter(function (s) { return s === 'shoes' || s === 'bag'; });
      var msg = form.querySelector('textarea[name="message"]');
      var text = 'I’m interested in the New Bowler Starter Set';
      if (hrs > 0) text += ', plus ' + hrs + (hrs === 1 ? ' extra one-hour session' : ' extra one-hour sessions');
      text += '.';
      if (have.length) text += ' I already have my own ' + have.join(' and ') + '.';
      if (msg && !msg.value) msg.value = text;
    }
  }

  /* ---------- click-to-load map (no request to Google until asked) ---------- */
  d.querySelectorAll('[data-map-embed]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      if (e.metaKey || e.ctrlKey || e.shiftKey) return;
      e.preventDefault();
      var f = d.createElement('iframe');
      f.src = a.getAttribute('data-map-embed');
      f.title = 'Map: Linn Lanes Bowling Center, 2250 S Main Rd, Lebanon, Oregon';
      f.loading = 'lazy';
      f.referrerPolicy = 'no-referrer-when-downgrade';
      f.setAttribute('allowfullscreen', '');
      a.replaceWith(f);
      f.focus();
    });
  });

  /* ---------- footer year ---------- */
  d.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();

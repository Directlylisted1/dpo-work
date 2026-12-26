/* DPO.WORK — motion and small interactions. No dependencies. */
(function () {
  'use strict';
  document.documentElement.classList.add('js');
  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* mobile nav */
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('site-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  /* reveal on scroll */
  var revealables = document.querySelectorAll('.reveal, .band-head');
  if ('IntersectionObserver' in window && !reduced) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) {
          e.target.classList.add('in');
          io.unobserve(e.target);
          if (e.target.querySelector('.stat-num')) countUp(e.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.1 });
    revealables.forEach(function (el) { io.observe(el); });
    var heroStats = document.querySelector('.hero-stats');
    if (heroStats) setTimeout(function () { countUp(heroStats); }, 700);
  } else {
    revealables.forEach(function (el) { el.classList.add('in'); });
  }

  /* ledger count-up */
  function countUp(scope) {
    scope.querySelectorAll('.stat-num[data-count]').forEach(function (el) {
      if (el.dataset.done) return;
      el.dataset.done = '1';
      var target = parseFloat(el.dataset.count);
      var prefix = el.dataset.prefix || '';
      var suffix = el.dataset.suffix || '';
      var decimals = (el.dataset.count.split('.')[1] || '').length;
      var t0 = null;
      var dur = 1400;
      function frame(t) {
        if (!t0) t0 = t;
        var p = Math.min((t - t0) / dur, 1);
        var eased = 1 - Math.pow(1 - p, 3);
        el.textContent = prefix + (target * eased).toFixed(decimals) + suffix;
        if (p < 1) requestAnimationFrame(frame);
      }
      if (reduced) { el.textContent = prefix + target.toFixed(decimals) + suffix; return; }
      requestAnimationFrame(frame);
    });
  }

  /* hero tombstone: strike the syndicate, stamp the direct listing */
  var plate = document.getElementById('hero-plate');
  if (plate) {
    var items = plate.querySelectorAll('.syn-list li');
    var stamp = plate.querySelector('.plate-stamp');
    function run() {
      items.forEach(function (li, i) {
        setTimeout(function () { li.classList.add('struck'); }, i * 380);
      });
      setTimeout(function () { if (stamp) stamp.classList.add('stamped'); }, items.length * 380 + 300);
    }
    if (reduced) {
      items.forEach(function (li) { li.classList.add('struck'); });
      if (stamp) stamp.classList.add('stamped');
    } else {
      setTimeout(run, 1600);
      plate.addEventListener('click', function () {
        items.forEach(function (li) { li.classList.remove('struck'); });
        if (stamp) stamp.classList.remove('stamped');
        setTimeout(run, 350);
      });
    }
  }

  /* photo fader */
  document.querySelectorAll('[data-fader]').forEach(function (fader) {
    var imgs = fader.querySelectorAll('img');
    if (imgs.length < 2 || reduced) return;
    var i = 0;
    setInterval(function () {
      imgs[i].classList.remove('active');
      i = (i + 1) % imgs.length;
      imgs[i].classList.add('active');
    }, 4600);
  });

  /* contact: compose a mailto with the form's fields */
  var form = document.getElementById('contact-form');
  if (form) {
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var v = function (id) { return (document.getElementById(id) || {}).value || ''; };
      var name = (v('c-first') + ' ' + v('c-last')).trim();
      var subject = 'DPO.WORK inquiry — ' + (name || 'confidential');
      var body = 'Name: ' + name + '\nEmail: ' + v('c-email') + '\nPhone / WhatsApp: ' + v('c-phone') + '\n\n' + v('c-message');
      window.location.href = 'mailto:info@directlylisted.com?subject=' +
        encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
    });
  }
})();

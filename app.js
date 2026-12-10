// Breeze Connect website: mega menus, mobile navigation, clinic floor plan, migration checklist and enquiry forms.
(function () {
  'use strict';

  // ---------------------------------------------------------------- Mega menus (hover with a short delay, click and keyboard)
  var triggers = Array.prototype.slice.call(document.querySelectorAll('.nav-trigger'));
  var hoverable = window.matchMedia('(hover: hover) and (min-width: 961px)');
  var closeTimer = null;

  function menuFor(t) { return document.getElementById(t.getAttribute('aria-controls')); }
  function setOpen(t, open) {
    t.setAttribute('aria-expanded', String(open));
    menuFor(t).hidden = !open;
  }
  function closeAll(except) {
    triggers.forEach(function (t) { if (t !== except) setOpen(t, false); });
  }

  triggers.forEach(function (trigger) {
    var item = trigger.closest('.nav-item');
    var menu = menuFor(trigger);

    trigger.addEventListener('click', function (e) {
      e.stopPropagation();
      var open = trigger.getAttribute('aria-expanded') === 'true';
      closeAll(trigger);
      setOpen(trigger, !open);
    });

    item.addEventListener('mouseenter', function () {
      if (!hoverable.matches) return;
      clearTimeout(closeTimer);
      closeAll(trigger);
      setOpen(trigger, true);
    });
    item.addEventListener('mouseleave', function () {
      if (!hoverable.matches) return;
      closeTimer = setTimeout(function () { setOpen(trigger, false); }, 180);
    });

    trigger.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') {
        e.preventDefault();
        closeAll(trigger);
        setOpen(trigger, true);
        var first = menu.querySelector('a');
        if (first) first.focus();
      }
    });
    menu.addEventListener('focusout', function (e) {
      if (!item.contains(e.relatedTarget)) setOpen(trigger, false);
    });
  });

  document.addEventListener('click', function (e) {
    if (!e.target.closest('.nav-item')) closeAll();
  });

  // ---------------------------------------------------------------- Mobile navigation
  var mobileToggle = document.querySelector('.menu-toggle');
  var mobileNav = document.getElementById('mobile-nav');
  function toggleMobile(open) {
    mobileToggle.setAttribute('aria-expanded', String(open));
    mobileToggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    mobileNav.hidden = !open;
  }
  if (mobileToggle && mobileNav) {
    mobileToggle.addEventListener('click', function () {
      toggleMobile(mobileToggle.getAttribute('aria-expanded') !== 'true');
    });
    mobileNav.addEventListener('click', function (e) { if (e.target.closest('a')) toggleMobile(false); });
  }

  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    var openTrigger = triggers.filter(function (t) { return t.getAttribute('aria-expanded') === 'true'; })[0];
    closeAll();
    if (openTrigger) openTrigger.focus();
    if (mobileToggle && mobileToggle.getAttribute('aria-expanded') === 'true') { toggleMobile(false); mobileToggle.focus(); }
  });

  // ---------------------------------------------------------------- Connected clinic floor plan
  var items = Array.prototype.slice.call(document.querySelectorAll('.scenario-item'));
  var spots = Array.prototype.slice.call(document.querySelectorAll('.hotspot'));
  function select(key) {
    items.forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.target === key)); });
    spots.forEach(function (s) { s.classList.toggle('active', s.dataset.hotspot === key); });
  }
  items.forEach(function (b) { b.addEventListener('click', function () { select(b.dataset.target); }); });
  spots.forEach(function (s) {
    s.addEventListener('click', function () {
      select(s.dataset.hotspot);
      var match = items.filter(function (b) { return b.dataset.target === s.dataset.hotspot; })[0];
      if (match) match.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    });
  });
  if (items.length) select(items[0].dataset.target);

  // ---------------------------------------------------------------- Migration checklist (saved in this browser)
  document.querySelectorAll('.checklist input[data-key]').forEach(function (box) {
    var key = 'breeze-' + box.dataset.key;
    try { box.checked = localStorage.getItem(key) === '1'; } catch (err) { /* storage unavailable */ }
    box.addEventListener('change', function () {
      try { localStorage.setItem(key, box.checked ? '1' : '0'); } catch (err) { /* storage unavailable */ }
    });
  });

  // ---------------------------------------------------------------- Partner portal demo video
  // Plays silently on loop once it scrolls into view, unless the visitor prefers reduced motion.
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('video.portal-video').forEach(function (v) {
    if (!reduce && 'IntersectionObserver' in window) {
      new IntersectionObserver(function (entries) {
        entries.forEach(function (en) { if (en.isIntersecting) { v.play().catch(function () {}); } else { v.pause(); } });
      }, { threshold: 0.4 }).observe(v);
    }
  });
  document.querySelectorAll('[data-play]').forEach(function (b) {
    b.addEventListener('click', function () {
      var v = document.getElementById(b.dataset.play);
      if (!v) return;
      v.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'center' });
      v.currentTime = 0;
      v.play().catch(function () {});
      v.focus();
    });
  });

  // ---------------------------------------------------------------- Sticky section tabs: highlight the section in view
  var tabLinks = Array.prototype.slice.call(document.querySelectorAll('.tabs-track a'));
  if (tabLinks.length && 'IntersectionObserver' in window) {
    var tabObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        tabLinks.forEach(function (a) {
          var on = a.getAttribute('href') === '#' + en.target.id;
          a.classList.toggle('active', on);
          if (on) a.scrollIntoView({ block: 'nearest', inline: 'nearest' });
        });
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    tabLinks.forEach(function (a) { var t = document.querySelector(a.getAttribute('href')); if (t) tabObs.observe(t); });
  }

  // ---------------------------------------------------------------- Enquiry forms
  // There is no form backend yet, so a valid form opens the visitor's email app with the enquiry filled in.
  document.querySelectorAll('form.enquiry').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var error = form.querySelector('.form-error');
      var valid = true;
      form.querySelectorAll('[required]').forEach(function (f) {
        var ok = f.value.trim() !== '' && (f.type !== 'email' || /.+@.+\..+/.test(f.value));
        f.setAttribute('aria-invalid', String(!ok));
        if (!ok) valid = false;
      });
      if (error) error.hidden = valid;
      if (!valid) { form.querySelector('[aria-invalid="true"]').focus(); return; }
      var d = new FormData(form);
      var interests = d.getAll('interest').join(', ') || 'Not specified';
      var body = 'Company name: ' + d.get('company') + '\nContact person: ' + d.get('name') + '\nEmail: ' + d.get('email') +
        '\nMobile: ' + d.get('mobile') + '\nInterested in: ' + interests + '\n\nExtra details:\n' + (d.get('details') || '');
      window.location.href = 'mailto:' + form.dataset.mailto + '?subject=' + encodeURIComponent(form.dataset.subject) + '&body=' + encodeURIComponent(body);
    });
  });
})();

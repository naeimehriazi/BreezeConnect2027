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

  // ---------------------------------------------------------------- SIP trunk line selector (figures from the SIP CIS documents)
  document.querySelectorAll('.line-selector').forEach(function (box) {
    var data = JSON.parse(box.getAttribute('data-sip'));
    var fmt = function (n) { return n.toLocaleString('en-AU'); };
    function show(lines) {
      box.querySelectorAll('.line-btn').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.lines === lines)); });
      box.querySelector('[data-lines-label]').textContent = lines;
      ['payg', 'unl', 'plus'].forEach(function (k) {
        var card = box.querySelector('[data-plan="' + k + '"]');
        var price = data[k][lines];
        card.classList.toggle('is-na', price === undefined);
        card.querySelector('[data-price]').textContent = price === undefined ? 'Not offered at ' + lines + ' lines' : '$' + fmt(price);
        card.querySelector('[data-unit]').hidden = price === undefined;
      });
      var strip = box.querySelector('[data-plus-strip]');
      var has = data.dids[lines] !== undefined;
      strip.classList.toggle('is-na', !has);
      box.querySelector('[data-dids]').textContent = has ? fmt(data.dids[lines]) : '–';
      box.querySelector('[data-mins]').textContent = has ? fmt(data.mins[lines]) : '–';
    }
    box.querySelectorAll('.line-btn').forEach(function (b) { b.addEventListener('click', function () { show(b.dataset.lines); }); });
    show('4');
  });

  // ---------------------------------------------------------------- Partner portal tour (sample data only, nothing is sent)
  document.querySelectorAll('[data-tour]').forEach(function (tour) {
    var all = function (sel) { return Array.prototype.slice.call(tour.querySelectorAll(sel)); };
    var tabs = all('.tour-list > .tour-item > button');
    var order = tabs.map(function (t) { return t.dataset.screen; });
    var toast = tour.querySelector('[data-tour-toast]');
    var toastTimer = null;
    var current = 0;
    var elapsed = 0;
    var phone = window.matchMedia('(max-width: 640px)');

    function say(text) {
      clearTimeout(toastTimer);
      toast.textContent = text;
      if (text) toastTimer = setTimeout(function () { toast.textContent = ''; }, 6000);
    }
    function show(name) {
      current = order.indexOf(name);
      closeNew();
      if (name !== 'nbn') setMode(0); // back to the short form, so the tour keeps its height
      say('');
      tabs.forEach(function (t, i) {
        t.setAttribute('aria-expanded', String(i === current));
        t.closest('.tour-item').classList.toggle('is-open', i === current);
        tour.querySelector('#screen-' + t.dataset.screen).hidden = i !== current;
      });
      all('.pa-side [data-go]').forEach(function (b) {
        if (b.dataset.go === name) b.setAttribute('aria-current', 'true'); else b.removeAttribute('aria-current');
      });
      elapsed = 0;
      paint();
      place();
    }

    // Phones: the tour becomes an accordion (like Microsoft 365's app list). The portal moves into the open item,
    // right under its text, and autorotation stops so the page never jumps by itself.
    var portalHome = tour.querySelector('.pa').parentNode;
    function place() {
      if (!portalHome) return;
      var pa = tour.querySelector('.pa');
      if (phone.matches) tabs[current].closest('.tour-item').appendChild(pa);
      else if (pa.parentNode !== portalHome) portalHome.appendChild(pa);
    }
    function keepInView(tab) {
      requestAnimationFrame(function () {
        var top = tab.getBoundingClientRect().top;
        if (top < 90) window.scrollBy({ top: top - 90, behavior: reduce ? 'auto' : 'smooth' });
      });
    }

    tabs.forEach(function (t) {
      t.addEventListener('click', function () {
        var item = t.closest('.tour-item');
        if (phone.matches && item.classList.contains('is-open')) {
          item.classList.remove('is-open'); // tap an open item to fold it away
          t.setAttribute('aria-expanded', 'false');
          return;
        }
        show(t.dataset.screen);
        if (phone.matches) keepInView(t);
      });
    });
    all('[data-go]').forEach(function (b) { b.addEventListener('click', function () { show(b.dataset.go); }); });
    all('[data-tour-say]').forEach(function (b) { b.addEventListener('click', function () { say(b.dataset.tourSay); }); });

    // Autorotation: each screen gets data-tour-seconds, shown by the line under its list item, then the tour moves on and loops.
    // It waits while the tour is off screen, the mouse is over the portal or the keyboard is in use, and stops once someone uses the portal.
    var portal = tour.querySelector('.pa');
    var playBtn = tour.querySelector('[data-tour-play]');
    var duration = (Number(tour.dataset.tourSeconds) || 7) * 1000;
    var playing = false;
    var inView = !('IntersectionObserver' in window);
    var hovering = false;
    var last = 0;

    function paint() {
      tabs[current].closest('.tour-item').style.setProperty('--progress', Math.min(elapsed / duration, 1));
    }
    function keyboardInUse() {
      var f = document.activeElement;
      return f !== playBtn && tour.contains(f) && f.matches(':focus-visible');
    }
    function tick(now) {
      if (!playing) return;
      var step = Math.min(now - last, 250);
      last = now;
      if (inView && !hovering && !keyboardInUse()) {
        elapsed += step;
        if (elapsed >= duration) show(order[(current + 1) % order.length]); else paint();
      }
      requestAnimationFrame(tick);
    }
    function setPlaying(on) {
      if (on === playing) return;
      playing = on;
      playBtn.querySelector('span').textContent = on ? 'Pause' : 'Play';
      playBtn.querySelector('use').setAttribute('href', on ? '#t-pause' : '#t-play');
      if (on) { last = performance.now(); requestAnimationFrame(tick); }
    }
    playBtn.hidden = false;
    playBtn.addEventListener('click', function () { setPlaying(!playing); });
    portal.addEventListener('pointerenter', function (e) { hovering = e.pointerType === 'mouse'; });
    portal.addEventListener('pointerleave', function () { hovering = false; });
    ['click', 'input'].forEach(function (type) { portal.addEventListener(type, function () { setPlaying(false); }); });
    if (!inView) {
      new IntersectionObserver(function (entries) { inView = entries[entries.length - 1].isIntersecting; }, { threshold: 0.2 }).observe(tour);
    }
    playing = true;
    setPlaying(false);
    if (!reduce && !phone.matches) setPlaying(true);
    function fitScreen() {
      tour.classList.toggle('is-accordion', phone.matches);
      playBtn.hidden = phone.matches;
      if (phone.matches) setPlaying(false);
      else if (!tour.querySelector('.tour-item.is-open')) show(order[current]);
      place();
    }
    if (phone.addEventListener) phone.addEventListener('change', fitScreen);
    fitScreen();

    var dark = tour.querySelector('[data-tour-dark]');
    dark.addEventListener('click', function () {
      dark.setAttribute('aria-pressed', String(tour.querySelector('.pa').classList.toggle('is-dark')));
    });

    // New Customer windows, following the live portal. Nothing is saved or sent, and the name and ID fields only
    // ever fill with sample text, so visitors cannot type real identity details into a public page.
    var modal = tour.querySelector('[data-nc]');
    var confirmBox = tour.querySelector('[data-nc-confirm]');
    var typeStep = tour.querySelector('[data-nc-step="type"]');
    var details = tour.querySelector('[data-nc-step="details"]');
    var openBtn = tour.querySelector('[data-nc-open]');
    var abn = details.elements.namedItem('abn');
    var searchBtn = tour.querySelector('[data-nc-search]');
    var nextBtn = tour.querySelector('[data-nc-next]');
    var ncMsg = tour.querySelector('[data-nc-msg]');
    var idType = tour.querySelector('[data-nc-id]');
    var idState = tour.querySelector('[data-nc-state]');
    var searched = false;

    function setInert(on) { all('.pa-top, .pa-body').forEach(function (el) { el.inert = on; }); }
    function closeNew() {
      if (!modal || modal.hidden) return;
      modal.hidden = true;
      confirmBox.hidden = true;
      modal.inert = false;
      setInert(false);
    }
    function finishNew() { closeNew(); openBtn.focus({ preventScroll: true }); }
    function kind() { return details.elements.namedItem('kind').value; }
    function refresh() {
      all('[data-nc-kind]').forEach(function (k) { k.hidden = k.dataset.ncKind !== kind(); });
      var passport = idType.value === 'passport';
      idState.hidden = passport;
      tour.querySelector('[data-nc-idno]').textContent = passport ? 'Passport No' : 'Licence No';
      searchBtn.disabled = !abn.value.trim();
      nextBtn.disabled = kind() === 'business' ? !searched : !Array.prototype.every.call(
        details.querySelectorAll('[data-nc-kind="personal"] input, [data-nc-kind="personal"] select'),
        function (f) { return f.value || f.closest('[hidden]'); });
    }
    function demoNote() {
      ncMsg.textContent = kind() === 'business' ? 'Demo only. Nothing is saved or sent.' : 'Demo only. Select a field to fill it with sample details. Nothing is saved or sent.';
    }
    // Keeps the top of a window clear of the sticky site header
    function reveal(el) {
      var top = el.getBoundingClientRect().top;
      if (top < 90) window.scrollBy({ top: top - 96, behavior: reduce ? 'auto' : 'smooth' });
    }
    function step(el) {
      typeStep.hidden = el !== typeStep;
      details.hidden = el !== details;
      el.focus({ preventScroll: true });
      reveal(el);
    }
    function askCancel() {
      confirmBox.hidden = false;
      modal.inert = true;
      tour.querySelector('[data-nc-no]').focus({ preventScroll: true });
    }
    function keepGoing() {
      confirmBox.hidden = true;
      modal.inert = false;
      tour.querySelector('[data-nc-cancel]').focus({ preventScroll: true });
    }
    function searchAbn() {
      if (!abn.value.trim()) return;
      searched = true;
      refresh();
      ncMsg.textContent = 'In the live portal, this searches the Australian Business Register and fills in the business details for you.';
    }

    openBtn.addEventListener('click', function () {
      say('');
      modal.hidden = false;
      setInert(true);
      step(typeStep);
    });
    tour.querySelector('[data-nc-close]').addEventListener('click', finishNew);
    all('[data-nc-info]').forEach(function (b) {
      b.addEventListener('click', function () {
        var open = b.getAttribute('aria-expanded') !== 'true';
        b.setAttribute('aria-expanded', String(open));
        b.textContent = (open ? '- ' : '+ ') + 'information';
        document.getElementById(b.getAttribute('aria-controls')).hidden = !open;
      });
    });
    all('[data-nc-type]').forEach(function (b) {
      b.addEventListener('click', function () {
        details.reset();
        searched = false;
        tour.querySelector('[data-nc-name]').textContent = b.dataset.ncType;
        refresh();
        demoNote();
        step(details);
      });
    });
    details.addEventListener('change', function (e) { refresh(); if (e.target.name === 'kind') { demoNote(); reveal(details); } });
    abn.addEventListener('input', function () { searched = false; refresh(); });
    abn.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); searchAbn(); } });
    searchBtn.addEventListener('click', searchAbn);
    all('[data-fill]').forEach(function (f) {
      function fillIn() { f.value = f.dataset.fill; refresh(); }
      f.addEventListener('click', fillIn);
      f.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); fillIn(); } });
    });
    all('[data-nc-say]').forEach(function (b) { b.addEventListener('click', function () { ncMsg.textContent = b.dataset.ncSay; }); });
    details.addEventListener('submit', function (e) {
      e.preventDefault();
      ncMsg.textContent = 'That’s the end of the demo. In the live portal, Next continues to the following step.';
    });
    tour.querySelector('[data-nc-cancel]').addEventListener('click', askCancel);
    tour.querySelector('[data-nc-no]').addEventListener('click', keepGoing);
    tour.querySelector('[data-nc-yes]').addEventListener('click', finishNew);
    portal.addEventListener('keydown', function (e) {
      if (e.key !== 'Escape' || modal.hidden) return;
      if (!confirmBox.hidden) keepGoing(); else if (!details.hidden) askCancel(); else finishNew();
    });

    // Customer search
    var filter = tour.querySelector('[data-tour-filter]');
    function runFilter() {
      var name = filter.elements.namedItem('name').value.trim().toLowerCase();
      var type = filter.elements.namedItem('type').value;
      var status = filter.elements.namedItem('status').value;
      var shown = all('#screen-customers tbody tr').filter(function (r) {
        var ok = r.cells[0].textContent.toLowerCase().indexOf(name) !== -1 && (!type || r.dataset.type === type) && (!status || r.dataset.status === status);
        r.hidden = !ok;
        return ok;
      }).length;
      tour.querySelector('.pa-empty').hidden = shown > 0;
      tour.querySelector('[data-tour-count]').textContent = shown ? 'Showing 1-' + shown + ' of ' + shown : 'No items found';
    }
    filter.addEventListener('submit', function (e) { e.preventDefault(); runFilter(); });
    filter.addEventListener('input', runFilter);

    // nbn check
    var nbn = tour.querySelector('[data-tour-nbn]');
    var field = nbn.elements.namedItem('q');
    var terms = nbn.elements.namedItem('terms');
    var modes = all('[data-mode]');
    var simple = tour.querySelector('[data-simple]');
    var advanced = tour.querySelector('[data-adv]');
    function ready() {
      var filled = advanced.hidden ? field.value.trim() : Array.prototype.every.call(
        advanced.querySelectorAll('input[required], select[data-must]'), function (f) { return f.value.trim(); });
      nbn.querySelector('.pa-btn').disabled = !(terms.checked && filled);
    }
    function setMode(i) {
      modes.forEach(function (x, n) { x.setAttribute('aria-pressed', String(n === i)); });
      nbn.querySelector('[data-mode-label]').textContent = modes[i].dataset.mode;
      field.value = i === 1 ? 'Sample location ID' : '1 Sample Street, Adelaide SA 5000';
      simple.hidden = i === 2;
      advanced.hidden = i !== 2;
      ready();
    }
    modes.forEach(function (m, i) { m.addEventListener('click', function () { setMode(i); }); });
    nbn.addEventListener('input', ready);
    nbn.addEventListener('change', ready);
    nbn.addEventListener('submit', function (e) {
      e.preventDefault();
      say('In the live portal, this checks whether nbn® is available at the site.');
    });
  });

  // ---------------------------------------------------------------- Homepage service stack carousel
  // Arrows move one card at a time; they grey out at either end and hide when every card fits.
  document.querySelectorAll('[data-carousel]').forEach(function (box) {
    var track = box.querySelector('.stack-track');
    var nav = box.querySelector('[data-carousel-nav]');
    var prev = box.querySelector('[data-carousel-prev]');
    var next = box.querySelector('[data-carousel-next]');
    if (!track || !prev || !next) return;
    function step() {
      var card = track.firstElementChild;
      return card ? card.getBoundingClientRect().width + (parseFloat(getComputedStyle(track).columnGap) || 0) : track.clientWidth;
    }
    function update() {
      var max = track.scrollWidth - track.clientWidth;
      nav.hidden = max < 4;
      prev.setAttribute('aria-disabled', track.scrollLeft < 4 ? 'true' : 'false');
      next.setAttribute('aria-disabled', track.scrollLeft > max - 4 ? 'true' : 'false');
    }
    function move(dir, btn) {
      if (btn.getAttribute('aria-disabled') === 'true') return;
      track.scrollBy({ left: dir * step() });
    }
    prev.addEventListener('click', function () { move(-1, prev); });
    next.addEventListener('click', function () { move(1, next); });
    track.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
    update();

    // Hover accordion: every card gets one fixed height, tall enough for any card to open its links
    // while its photo shrinks (to 72px at most). The row never changes height, so nothing below moves.
    var canHover = window.matchMedia('(hover: hover) and (pointer: fine)');
    function reserve() {
      track.style.removeProperty('--card-h');
      if (!canHover.matches) return;
      var height = 0;
      Array.prototype.forEach.call(track.children, function (card) {
        var links = card.querySelector('.service-links');
        var photo = card.querySelector('.stack-photo');
        var shut = card.offsetHeight - (links ? links.offsetHeight : 0);
        var need = shut;
        if (links) {
          card.style.setProperty('--links-h', links.scrollHeight + 'px');
          need = shut + links.scrollHeight + 14 - (photo ? Math.max(0, photo.offsetHeight - 72) : 0);
        }
        height = Math.max(height, shut, need);
      });
      track.style.setProperty('--card-h', Math.ceil(height) + 'px');
    }
    window.addEventListener('resize', reserve);
    if (canHover.addEventListener) canHover.addEventListener('change', reserve);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(reserve);
    reserve();
  });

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

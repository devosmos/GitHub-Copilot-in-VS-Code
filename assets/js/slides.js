/* =================================================================
   MASTERING GITHUB COPILOT — Slide Navigation Engine
   Keyboard / Click / Touch / Scroll / Hash / Progress / Dots
   ================================================================= */

(function () {
  'use strict';

  // ── State ────────────────────────────────────────────────────
  let currentSlide = 0;
  let slides = [];
  let totalSlides = 0;

  // ── DOM references (set on init) ─────────────────────────────
  let progressBar, slideCounter, navDotsContainer, keyboardHelp;

  // ── Initialise ───────────────────────────────────────────────
  function init() {
    slides = Array.from(document.querySelectorAll('.slide-deck .slide'));
    totalSlides = slides.length;
    if (totalSlides === 0) return;

    // Create UI
    createProgressBar();
    createSlideCounter();
    createNavDots();
    createKeyboardHelp();
    createClickZones();

    // Read hash
    const hash = window.location.hash;
    if (hash && hash.startsWith('#slide-')) {
      const num = parseInt(hash.replace('#slide-', ''), 10);
      if (num >= 1 && num <= totalSlides) currentSlide = num - 1;
    }

    goToSlide(currentSlide, false);

    // Keyboard
    document.addEventListener('keydown', handleKeyboard);

    // Touch / swipe (horizontal-dominant only)
    let touchStartX = 0;
    let touchStartY = 0;
    document.addEventListener('touchstart', e => {
      touchStartX = e.touches[0].clientX;
      touchStartY = e.touches[0].clientY;
    }, { passive: true });
    document.addEventListener('touchend', e => {
      const dx = e.changedTouches[0].clientX - touchStartX;
      const dy = e.changedTouches[0].clientY - touchStartY;
      if (Math.abs(dx) > 60 && Math.abs(dx) > Math.abs(dy) * 1.5) {
        dx > 0 ? prev() : next();
      }
    }, { passive: true });

    // Hash change
    window.addEventListener('hashchange', () => {
      const h = window.location.hash;
      if (h.startsWith('#slide-')) {
        const n = parseInt(h.replace('#slide-', ''), 10) - 1;
        if (n !== currentSlide && n >= 0 && n < totalSlides) goToSlide(n);
      }
    });

    // Wheel navigation disabled — use arrows, dots, or click zones to navigate

    // Animate first slide content
    animateSlideContent(currentSlide);
  }

  // ── Navigation ───────────────────────────────────────────────
  function next() {
    if (currentSlide < totalSlides - 1) goToSlide(currentSlide + 1);
  }

  function prev() {
    if (currentSlide > 0) goToSlide(currentSlide - 1);
  }

  function goToSlide(index, animate = true) {
    if (index < 0 || index >= totalSlides) return;

    var prevIndex = currentSlide;
    currentSlide = index;

    slides.forEach(function (slide, i) {
      slide.classList.remove('active', 'prev');
      if (i === currentSlide) {
        slide.classList.add('active');
        slide.scrollTop = 0;          // reset scroll on slide entry
      } else if (i < currentSlide) {
        slide.classList.add('prev');
      }
    });

    // Update UI
    updateProgressBar();
    updateSlideCounter();
    updateNavDots();

    // Hash (silent)
    history.replaceState(null, '', '#slide-' + (currentSlide + 1));

    // Animate content
    if (animate && prevIndex !== currentSlide) {
      animateSlideContent(currentSlide);
    }
  }

  // ── Animate slide children ───────────────────────────────────
  function animateSlideContent(index) {
    var slide = slides[index];
    if (!slide) return;
    var items = slide.querySelectorAll('.animate-in');
    items.forEach(function (el, i) {
      el.style.opacity = '0';
      el.style.transform = 'translateY(20px)';
      setTimeout(function () {
        el.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
        el.style.opacity = '1';
        el.style.transform = 'translateY(0)';
      }, 100 + i * 100);
    });
  }

  // ── Progress Bar ─────────────────────────────────────────────
  function createProgressBar() {
    progressBar = document.createElement('div');
    progressBar.className = 'progress-bar';
    document.body.appendChild(progressBar);
  }

  function updateProgressBar() {
    if (progressBar) {
      var pct = totalSlides > 1 ? ((currentSlide + 1) / totalSlides) * 100 : 100;
      progressBar.style.width = pct + '%';
    }
  }

  // ── Slide Counter ────────────────────────────────────────────
  function createSlideCounter() {
    slideCounter = document.createElement('div');
    slideCounter.className = 'slide-counter';
    document.body.appendChild(slideCounter);
  }

  function updateSlideCounter() {
    if (slideCounter) {
      slideCounter.textContent = (currentSlide + 1) + ' / ' + totalSlides;
    }
  }

  // ── Navigation Dots ──────────────────────────────────────────
  function createNavDots() {
    navDotsContainer = document.createElement('nav');
    navDotsContainer.className = 'slide-nav';
    navDotsContainer.setAttribute('aria-label', 'Slide navigation');

    for (var i = 0; i < totalSlides; i++) {
      var dot = document.createElement('button');
      dot.className = 'nav-dot';
      dot.setAttribute('aria-label', 'Go to slide ' + (i + 1));
      (function (idx) {
        dot.addEventListener('click', function () { goToSlide(idx); });
      })(i);
      navDotsContainer.appendChild(dot);
    }

    document.body.appendChild(navDotsContainer);
  }

  function updateNavDots() {
    if (!navDotsContainer) return;
    var dots = navDotsContainer.querySelectorAll('.nav-dot');
    dots.forEach(function (dot, i) {
      dot.classList.toggle('active', i === currentSlide);
    });
  }

  // ── Click Zones ──────────────────────────────────────────────
  // Edge zones provide cursor hints and navigation on empty space.
  // They detect interactive content underneath (resize grips, buttons,
  // links, code blocks) and pass events through when needed.
  function createClickZones() {
    var leftZone = document.createElement('div');
    leftZone.style.cssText = 'position:fixed;top:0;left:0;width:10%;height:100%;z-index:50;cursor:w-resize;';

    var rightZone = document.createElement('div');
    rightZone.style.cssText = 'position:fixed;top:0;right:0;width:10%;height:100%;z-index:50;cursor:e-resize;';

    // Interactive selectors that should receive events instead of navigation
    var INTERACTIVE = '.code-resize-grip, .code-copy-btn, .code-expand-btn, button, a, input, select, textarea, pre';

    // Check what element is underneath by temporarily hiding the zone
    function interactiveElementAt(zone, x, y) {
      zone.style.pointerEvents = 'none';
      var el = document.elementFromPoint(x, y);
      zone.style.pointerEvents = '';
      return el && el.closest(INTERACTIVE) ? el : null;
    }

    // On pointerdown, if an interactive element is underneath, disable
    // the zone for the duration of the interaction so the underlying
    // element receives mousedown / mousemove / mouseup events.
    function addPassthrough(zone) {
      zone.addEventListener('pointerdown', function (e) {
        var target = interactiveElementAt(zone, e.clientX, e.clientY);
        if (!target) return;

        // Disable zone so subsequent events hit the real target
        zone.style.pointerEvents = 'none';

        // Forward the initial mousedown to the element underneath
        var fwd = new MouseEvent('mousedown', {
          bubbles: true, cancelable: true,
          clientX: e.clientX, clientY: e.clientY,
          button: e.button, buttons: e.buttons
        });
        target.dispatchEvent(fwd);

        // Re-enable zone once the interaction ends
        function restore() {
          zone.style.pointerEvents = '';
          document.removeEventListener('pointerup', restore);
        }
        document.addEventListener('pointerup', restore);
      });
    }

    addPassthrough(leftZone);
    addPassthrough(rightZone);

    leftZone.addEventListener('click', function (e) {
      if (!interactiveElementAt(leftZone, e.clientX, e.clientY)) {
        e.preventDefault(); prev();
      }
    });
    rightZone.addEventListener('click', function (e) {
      if (!interactiveElementAt(rightZone, e.clientX, e.clientY)) {
        e.preventDefault(); next();
      }
    });

    document.body.appendChild(leftZone);
    document.body.appendChild(rightZone);
  }

  // ── Keyboard Help Overlay ────────────────────────────────────
  function createKeyboardHelp() {
    keyboardHelp = document.createElement('div');
    keyboardHelp.className = 'keyboard-help';
    keyboardHelp.innerHTML =
      '<div class="keyboard-help-inner">' +
      '<h3>Keyboard Shortcuts</h3>' +
      '<dl>' +
      '<dt><kbd>\u2192</kbd></dt><dd>Next slide</dd>' +
      '<dt><kbd>\u2190</kbd></dt><dd>Previous slide</dd>' +
      '<dt><kbd>\u2191</kbd> <kbd>\u2193</kbd></dt><dd>Scroll within slide</dd>' +
      '<dt><kbd>Home</kbd></dt><dd>First slide</dd>' +
      '<dt><kbd>End</kbd></dt><dd>Last slide</dd>' +
      '<dt><kbd>?</kbd></dt><dd>Toggle this help</dd>' +
      '<dt><kbd>Esc</kbd></dt><dd>Close overlay</dd>' +
      '</dl></div>';
    keyboardHelp.addEventListener('click', function (e) {
      if (e.target === keyboardHelp) toggleHelp();
    });
    document.body.appendChild(keyboardHelp);
  }

  function toggleHelp() {
    if (keyboardHelp) keyboardHelp.classList.toggle('visible');
  }

  // ── Keyboard Handler ─────────────────────────────────────────
  function handleKeyboard(e) {
    if (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA' || e.target.tagName === 'SELECT') return;

    switch (e.key) {
      case 'ArrowRight':
        e.preventDefault();
        next();
        break;
      case 'ArrowLeft':
        e.preventDefault();
        prev();
        break;
      case 'Home':
        e.preventDefault();
        goToSlide(0);
        break;
      case 'End':
        e.preventDefault();
        goToSlide(totalSlides - 1);
        break;
      case '?':
        toggleHelp();
        break;
      case 'Escape':
        if (keyboardHelp && keyboardHelp.classList.contains('visible')) {
          toggleHelp();
        }
        break;
      // ArrowUp, ArrowDown, Space — let browser handle scrolling within the slide
    }
  }

  // ── Expose for external use ──────────────────────────────────
  window.SlideEngine = { next: next, prev: prev, goToSlide: goToSlide };

  // ── Boot ─────────────────────────────────────────────────────
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }

})();

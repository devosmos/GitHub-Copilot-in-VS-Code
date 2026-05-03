/* =================================================================
   MASTERING GITHUB COPILOT — Code Block Enhancements
   Copy-to-clipboard  |  Expand / Collapse  |  Drag Resize
   ================================================================= */

(function () {
  'use strict';

  var COLLAPSE_THRESHOLD = 220; // px — blocks taller than this get a toggle

  function init() {
    var blocks = document.querySelectorAll('pre');
    blocks.forEach(enhance);
  }

  function enhance(pre) {
    // Skip if already enhanced
    if (pre.dataset.enhanced) return;
    pre.dataset.enhanced = '1';

    addCopyButton(pre);
    addExpandCollapse(pre);
    addResizeGrip(pre);
  }

  // ── Copy Button ──────────────────────────────────────────────
  function addCopyButton(pre) {
    var btn = document.createElement('button');
    btn.className = 'code-copy-btn';
    btn.textContent = '📋 Copy';
    btn.type = 'button';
    btn.setAttribute('aria-label', 'Copy code to clipboard');

    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var code = pre.querySelector('code');
      var text = code ? code.textContent : pre.textContent;

      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(function () {
          flash(btn);
        }).catch(function () {
          fallbackCopy(text, btn);
        });
      } else {
        fallbackCopy(text, btn);
      }
    });

    pre.appendChild(btn);
  }

  function flash(btn) {
    btn.textContent = '✓ Copied!';
    btn.classList.add('copied');
    setTimeout(function () {
      btn.textContent = '📋 Copy';
      btn.classList.remove('copied');
    }, 2000);
  }

  function fallbackCopy(text, btn) {
    var ta = document.createElement('textarea');
    ta.value = text;
    ta.style.cssText = 'position:fixed;left:-9999px;top:-9999px;';
    document.body.appendChild(ta);
    ta.select();
    try {
      document.execCommand('copy');
      flash(btn);
    } catch (e) { /* silent */ }
    document.body.removeChild(ta);
  }

  // ── Expand / Collapse ────────────────────────────────────────
  function addExpandCollapse(pre) {
    // Measure natural height (need to ensure it's rendered)
    requestAnimationFrame(function () {
      var natural = pre.scrollHeight;
      if (natural <= COLLAPSE_THRESHOLD) return;

      pre.classList.add('code-collapsible', 'code-collapsed');

      var bar = document.createElement('div');
      bar.className = 'code-expand-bar';

      var btn = document.createElement('button');
      btn.className = 'code-expand-btn';
      btn.type = 'button';
      btn.textContent = '▼ Show more';

      btn.addEventListener('click', function (e) {
        e.stopPropagation();
        var collapsed = pre.classList.toggle('code-collapsed');
        btn.textContent = collapsed ? '▼ Show more' : '▲ Show less';
        if (collapsed) {
          pre.style.height = '';
          bar.style.display = '';
          bar.style.background = 'linear-gradient(to bottom, transparent 0%, var(--bg-code) 70%)';
        } else {
          bar.style.display = 'none';
        }
      });

      bar.appendChild(btn);
      pre.appendChild(bar);
    });
  }

  // ── Corner Resize Grip (bottom-right, both dimensions) ──────
  function addResizeGrip(pre) {
    var grip = document.createElement('div');
    grip.className = 'code-resize-grip';
    grip.title = 'Drag to resize';
    pre.appendChild(grip);

    var startX, startY, startW, startH;

    function begin(x, y) {
      startX = x;
      startY = y;
      startW = pre.offsetWidth;
      startH = pre.offsetHeight;
      pre.classList.add('resizing');
      grip.classList.add('dragging');
    }

    function move(x, y) {
      var w = Math.max(200, startW + (x - startX));
      var h = Math.max(60, startH + (y - startY));
      pre.style.width = w + 'px';
      pre.style.height = h + 'px';
      pre.style.maxWidth = 'none';
      pre.style.maxHeight = 'none';
      pre.style.flexShrink = '0';
    }

    function end() {
      pre.classList.remove('resizing');
      grip.classList.remove('dragging');
    }

    // Mouse
    grip.addEventListener('mousedown', function (e) {
      e.preventDefault();
      e.stopPropagation();
      begin(e.clientX, e.clientY);
      function onMove(ev) { move(ev.clientX, ev.clientY); }
      function onUp() {
        end();
        document.removeEventListener('mousemove', onMove);
        document.removeEventListener('mouseup', onUp);
      }
      document.addEventListener('mousemove', onMove);
      document.addEventListener('mouseup', onUp);
    });

    // Touch
    grip.addEventListener('touchstart', function (e) {
      e.preventDefault();
      e.stopPropagation();
      var t = e.touches[0];
      begin(t.clientX, t.clientY);
      function onTMove(ev) {
        var tc = ev.touches[0];
        move(tc.clientX, tc.clientY);
      }
      function onTEnd() {
        end();
        document.removeEventListener('touchmove', onTMove);
        document.removeEventListener('touchend', onTEnd);
      }
      document.addEventListener('touchmove', onTMove, { passive: false });
      document.addEventListener('touchend', onTEnd);
    }, { passive: false });
  }

  // ── Boot ─────────────────────────────────────────────────────
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }

})();

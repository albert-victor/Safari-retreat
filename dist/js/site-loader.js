/**
 * Site-wide entrance: equalizer bars + "Loading" → curtain slide up (no white gap).
 */
(function () {
  var root = document.documentElement;
  var LOADER_KEY = 'sbr-site-loader-enabled';
  /* One minimum from first paint; no extra wait after load (avoids white pause) */
  var MIN_SHOW_MS = 1400;
  var MAX_MS = 14000;
  var EXIT_MS = 950;

  function barsMarkup() {
    return (
      '<div class="sbr-site-loader__stack">' +
      '<div class="ld-bars" role="presentation" aria-hidden="true">' +
      '<span></span><span></span><span></span><span></span><span></span></div>' +
      '<p class="sbr-site-loader__label">Loading</p>' +
      '</div>'
    );
  }

  function finish(overlay) {
    root.classList.add('sbr-revealing', 'sbr-enter-rise');
    root.classList.remove('sbr-loading');
    overlay.classList.add('is-exiting');

    function cleanup() {
      if (!overlay.parentNode) return;
      overlay.remove();
      root.classList.remove('sbr-revealing', 'sbr-enter-rise');
    }

    overlay.addEventListener(
      'animationend',
      function (e) {
        if (e.target !== overlay || e.animationName !== 'sbrLoaderExitUp') return;
        cleanup();
      },
      { once: true }
    );

    window.setTimeout(cleanup, EXIT_MS + 100);
  }

  function beginTiming(overlay) {
    var started = Date.now();
    var pageLoaded = document.readyState === 'complete';
    var done = false;

    function tryFinish() {
      if (done) return;
      if (!pageLoaded) return;
      if (Date.now() - started < MIN_SHOW_MS) return;
      done = true;
      finish(overlay);
    }

    function onLoad() {
      pageLoaded = true;
      tryFinish();
    }

    if (pageLoaded) {
      tryFinish();
    } else {
      window.addEventListener('load', onLoad);
    }

    window.setTimeout(tryFinish, MIN_SHOW_MS);
    window.setTimeout(tryFinish, MIN_SHOW_MS + 50);

    window.setTimeout(function () {
      pageLoaded = true;
      tryFinish();
    }, MAX_MS);
  }

  function run() {
    try {
      if (localStorage.getItem(LOADER_KEY) === 'off') {
        root.classList.remove('sbr-loading');
        return;
      }
    } catch (err) { /* continue */ }

    if (!root.classList.contains('sbr-loading')) {
      root.classList.add('sbr-loading');
    }

    var overlay = document.createElement('div');
    overlay.className = 'sbr-site-loader';
    overlay.setAttribute('role', 'status');
    overlay.setAttribute('aria-live', 'polite');
    overlay.setAttribute('aria-label', 'Loading');
    overlay.innerHTML = barsMarkup();
    document.body.appendChild(overlay);

    requestAnimationFrame(function () {
      requestAnimationFrame(function () {
        beginTiming(overlay);
      });
    });
  }

  if (document.body) {
    run();
  } else {
    document.addEventListener('DOMContentLoaded', run);
  }
})();
/**
 * CrewHub Hero Carousel
 * Smooth crossfade between hero background slides.
 * No dependencies — pure vanilla JS.
 */
(function () {
  'use strict';

  var INTERVAL = 7000;   // ms between slide changes
  var FADE_MS  = 1600;   // must match CSS transition duration

  var slides   = document.querySelectorAll('.hero-bg');
  var dots     = document.querySelectorAll('.hero-dot');
  var current  = 0;
  var timer    = null;

  if (!slides.length) return;

  /* ------------------------------------------------------------------
     Lazy-load real images if present; fall back to CSS gradients.
  ------------------------------------------------------------------ */
  slides.forEach(function (slide) {
    var src = slide.getAttribute('data-bg');
    if (!src) return;

    var img = new Image();
    img.onload = function () {
      slide.style.backgroundImage = 'url(' + src + ')';
    };
    img.src = src;
    // On error: CSS gradient fallback stays — no action needed.
  });

  /* ------------------------------------------------------------------
     Slide logic
  ------------------------------------------------------------------ */
  function goTo(index) {
    if (index === current) return;

    slides[current].classList.remove('active');
    if (dots[current]) dots[current].classList.remove('active');

    current = ((index % slides.length) + slides.length) % slides.length;

    slides[current].classList.add('active');
    if (dots[current]) dots[current].classList.add('active');
  }

  function next() {
    goTo(current + 1);
  }

  function startTimer() {
    if (timer) clearInterval(timer);
    timer = setInterval(next, INTERVAL);
  }

  /* ------------------------------------------------------------------
     Dot click handlers
  ------------------------------------------------------------------ */
  dots.forEach(function (dot, i) {
    dot.addEventListener('click', function () {
      goTo(i);
      startTimer(); // reset interval after manual navigation
    });
  });

  /* ------------------------------------------------------------------
     Pause on hover (optional UX touch)
  ------------------------------------------------------------------ */
  var heroEl = document.querySelector('.hero');
  if (heroEl) {
    heroEl.addEventListener('mouseenter', function () { clearInterval(timer); });
    heroEl.addEventListener('mouseleave', startTimer);
  }

  /* ------------------------------------------------------------------
     Initialise
  ------------------------------------------------------------------ */
  slides[0].classList.add('active');
  if (dots[0]) dots[0].classList.add('active');
  startTimer();
}());

/* Soulmaru media box behaviour
 * - '교체' button (top right) stays hidden; it appears when the pointer or finger comes near the box.
 * - Clicking the button opens a file picker on the PC/phone; the chosen image/video is inserted in place.
 * - Clicking any other part of the media opens it greatly enlarged (lightbox).
 */
(function () {
  'use strict';
  var NEAR = 90; // px: how close the pointer must come to the box before the button shows
  var lang = (document.documentElement.lang || 'ko').slice(0, 2);
  var T = lang === 'en'
    ? { swap: 'Replace', src: 'Source: ', mine: 'Source: my file', close: 'Close' }
    : { swap: '교체', src: '출처: ', mine: '출처: 직접 올린 파일', close: '닫기' };

  function boxOf(m) { return m.closest('[data-sm-box]') || m.parentElement; }

  function setup(box) {
    if (box.__sm) return; box.__sm = true;
    box.classList.add('sm-box');
    if (getComputedStyle(box).position === 'static') box.style.position = 'relative';
    var btn = document.createElement('button');
    btn.type = 'button'; btn.className = 'sm-swap'; btn.textContent = T.swap;
    btn.setAttribute('aria-label', T.swap);
    var input = document.createElement('input');
    input.type = 'file'; input.accept = 'image/*,video/*'; input.hidden = true;
    btn.addEventListener('click', function (e) { e.preventDefault(); e.stopPropagation(); input.click(); });
    input.addEventListener('change', function () {
      var f = input.files && input.files[0]; if (!f) return;
      replaceIn(box, f); input.value = '';
    });
    box.appendChild(btn); box.appendChild(input);
  }

  function replaceIn(box, file) {
    var url = URL.createObjectURL(file);
    var isVideo = /^video\//.test(file.type);
    var media = box.querySelectorAll('img.sm-media, video.sm-media');
    if (!media.length) return;
    var first = media[0];
    var el;
    if (isVideo) {
      el = document.createElement('video');
      el.muted = true; el.loop = true; el.autoplay = true; el.playsInline = true;
      el.setAttribute('playsinline', ''); el.src = url;
    } else {
      el = document.createElement('img'); el.src = url; el.alt = file.name;
    }
    el.className = first.className; el.classList.add('sm-media');
    if (first.getAttribute('style')) el.setAttribute('style', first.getAttribute('style'));
    first.replaceWith(el);
    for (var i = 1; i < media.length; i++) { // hover twins etc.
      if (media[i].tagName === 'IMG' && !isVideo) { media[i].src = url; media[i].removeAttribute('srcset'); }
    }
    if (isVideo) el.play && el.play().catch(function () {});
    var cap = box.nextElementSibling;
    if (cap && cap.classList.contains('sm-credit')) cap.textContent = T.mine + ' (' + file.name + ')';
  }

  function lightbox(m) {
    var box = boxOf(m), cap = box && box.nextElementSibling;
    var lb = document.createElement('div'); lb.className = 'sm-lightbox'; lb.setAttribute('role', 'dialog');
    var big;
    if (m.tagName === 'VIDEO') {
      big = document.createElement('video'); big.src = m.currentSrc || m.src; big.controls = true; big.autoplay = true; big.loop = true; big.muted = true;
    } else {
      big = document.createElement('img'); big.src = m.getAttribute('data-sm-full') || m.currentSrc || m.src; big.alt = m.alt || '';
    }
    var x = document.createElement('button'); x.className = 'sm-lb-close'; x.type = 'button'; x.innerHTML = '&times;'; x.setAttribute('aria-label', T.close);
    lb.appendChild(x); lb.appendChild(big);
    if (cap && cap.classList.contains('sm-credit')) { var c = cap.cloneNode(true); c.className = 'sm-lb-cap'; lb.appendChild(c); }
    function close() { lb.remove(); document.removeEventListener('keydown', esc); }
    function esc(e) { if (e.key === 'Escape') close(); }
    lb.addEventListener('click', function (e) { if (e.target === lb || e.target === x || e.target === big) close(); });
    document.addEventListener('keydown', esc);
    document.body.appendChild(lb);
  }

  function init() {
    var media = document.querySelectorAll('img.sm-media, video.sm-media');
    for (var i = 0; i < media.length; i++) setup(boxOf(media[i]));
    document.addEventListener('click', function (e) {
      var m = e.target.closest && e.target.closest('img.sm-media, video.sm-media');
      if (!m) return;
      e.preventDefault(); e.stopPropagation();
      lightbox(m);
    }, true);
    // proximity: show the button only when the pointer is close to the box
    var boxes = document.querySelectorAll('.sm-box'), raf = 0, px = -1e4, py = -1e4;
    function update() {
      raf = 0;
      for (var j = 0; j < boxes.length; j++) {
        var r = boxes[j].getBoundingClientRect();
        var dx = Math.max(r.left - px, 0, px - r.right), dy = Math.max(r.top - py, 0, py - r.bottom);
        boxes[j].classList.toggle('sm-near', dx * dx + dy * dy <= NEAR * NEAR);
      }
    }
    function move(x, y) { px = x; py = y; if (!raf) raf = requestAnimationFrame(update); }
    document.addEventListener('pointermove', function (e) { move(e.clientX, e.clientY); }, { passive: true });
    document.addEventListener('touchstart', function (e) { var t = e.touches[0]; if (t) move(t.clientX, t.clientY); }, { passive: true });
    window.addEventListener('scroll', function () { if (!raf) raf = requestAnimationFrame(update); }, { passive: true });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();

/* Course prices for the Rental Insiders Course, shown on every page with a buy button.
   Regular price everywhere. The one exception is the masterclass price ($170 / €147), for visitors who come
   from the free masterclass (?offer=mc on the checkout link) inside their own 3-day window. The server decides:
   /api/mc says whether this visitor's window is open, and functions/api/checkout/session.js checks it again
   before Stripe charges anything.
   Currency: EUR or USD (prices set in EUR, USD at a fixed rate), chosen with the toggle; remembered on this
   device and passed to the checkout as ?cur=eur. */
(function () {
  var RATE = 1.156;
  var TABLE = {
    eur: { reg: 297, mc: 147, split: 99, splitMc: 49 },
    usd: { reg: 343, mc: 170, split: 114, splitMc: 57 }
  };
  var O = window.FH_OFFER = { phase: 'after', months: 3, rate: RATE };
  // Coming from the masterclass with ?offer=mc: show the masterclass price while we ask the server.
  O.mcOffer = /[?&]offer=mc\b/.test(location.search);
  if (O.mcOffer) O.phase = 'mc';
  var P = {};
  function setPrices() {
    var t = TABLE[O.cur] || TABLE.usd, mc = O.phase === 'mc';
    P.one = mc ? t.mc : t.reg; P.was = mc ? t.reg : 0; P.split = mc ? t.splitMc : t.split; P.splitWas = mc ? t.split : 0;
    O.one = P.one; O.was = P.was; O.split = P.split; O.splitWas = P.splitWas; O.reg = t.reg; O.bfOne = t.mc; O.regSplit = t.split;
  }
  var cur = 'usd';
  try { var qc = (location.search.match(/[?&]cur=(eur|usd)/) || [])[1]; var sv = localStorage.getItem('fh_cur'); cur = qc || (sv === 'eur' || sv === 'usd' ? sv : (/^Europe\//.test(Intl.DateTimeFormat().resolvedOptions().timeZone || '') ? 'eur' : 'usd')); } catch (e) {}
  O.cur = cur;
  setPrices();
  function m(n) { return (O.cur === 'eur' ? '€' : '$') + n; }
  O.money = m;

  function $$(sel) { return [].slice.call(document.querySelectorAll(sel)); }
  function set(name, html) { $$('[data-o="' + name + '"]').forEach(function (el) { el.innerHTML = html; }); }
  function show(name, on) { $$('[data-o="' + name + '"]').forEach(function (el) { el.hidden = !on; }); }

  function fill() {
    var mc = O.phase === 'mc', n = O.months;
    set('price', mc ? '<s>' + m(O.reg) + '</s> ' + m(O.bfOne) : m(O.reg));
    set('price-plain', m(P.one));
    set('cta', 'Get instant access for ' + m(P.one));
    set('was1', mc ? '<s>' + m(O.reg) + '</s>' : '');
    set('now1', m(P.one));
    set('save', mc ? 'Masterclass price: you save ' + m(O.reg - O.bfOne) : 'Lifetime access, no subscription');
    set('was2', mc ? '<s>' + n + ' × ' + m(P.splitWas) + '</s>' : '');
    set('now2', n + ' × ' + m(P.split));
    set('tot2', m(P.split * n) + ' total, paid monthly');
    set('split-note', 'Start today, pay in ' + n + ' months');
    // Add-on prices (calculator, guides): the same amount in both currencies, as on the checkout.
    $$('[data-o="m"]').forEach(function (el) { el.textContent = m(Number(el.getAttribute('data-amt'))); });
    $$('[data-o="vs"]').forEach(function (el) { var v = Number(el.getAttribute('data-v')); el.textContent = m(O.cur === 'usd' ? Math.round(v * RATE) : v); });
    // Total value of everything inside: course + Profit Calculator (97) + starter kit (150) + scripts (50), set in EUR.
    var val = O.reg + [97, 150, 50].reduce(function (t, v) { return t + (O.cur === 'eur' ? v : Math.round(v * RATE)); }, 0);
    set('bar', 'The full course + host starter kit: total value <s>' + m(val) + '</s> <b class="bar-now">' + m(P.one) + '</b>');
    set('headline', mc ? 'Your masterclass price ends in' : '');
    set('mc-note', '*In the video we mention our old guide and its price. That guide is now the full Rental Insiders Course: <b>' + (mc ? '<s>' + m(O.reg) + '</s> ' + m(O.bfOne) : m(O.reg)) + '</b>.');
    $$('a[data-buy]').forEach(function (a) { a.textContent = a.getAttribute('data-buy'); a.classList.remove('is-soon'); a.removeAttribute('aria-disabled'); });
    $$('small.upnote').forEach(function (el) { el.hidden = true; });
    set('barbtn', 'Get the course');
    show('countdown', mc && !!O.mcEnd);
    show('headline', mc && !!O.mcEnd);
    $$('[data-o="cur"] button').forEach(function (b) { b.setAttribute('aria-checked', b.getAttribute('data-cur') === O.cur ? 'true' : 'false'); });
    $$('a[href*="/checkout"]').forEach(function (a) {
      var h = a.getAttribute('href').replace(/([?&])cur=(eur|usd)&?/, '$1').replace(/[?&]$/, '');
      if (O.cur === 'eur') h += (h.indexOf('?') < 0 ? '?' : '&') + 'cur=eur';
      a.setAttribute('href', h);
    });
    document.documentElement.setAttribute('data-phase', O.phase);
  }
  O.setCur = function (c) { O.cur = c; setPrices(); try { localStorage.setItem('fh_cur', c); } catch (e) {} fill(); if (O.onchange) O.onchange(); };
  document.addEventListener('click', function (e) { var b = e.target.closest && e.target.closest('[data-o="cur"] button'); if (b) O.setCur(b.getAttribute('data-cur')); });

  var timer = null, skew = 0;
  function tick() {
    var left = Math.max(0, (O.mcEnd || 0) - (Date.now() - skew));
    var d = Math.floor(left / 864e5), h = Math.floor(left / 36e5) % 24, mm = Math.floor(left / 6e4) % 60, s = Math.floor(left / 1e3) % 60;
    set('countdown', [[d, 'Days'], [h, 'Hours'], [mm, 'Min'], [s, 'Sec']].map(function (x) {
      return '<span class="cd-u"><b>' + (x[0] < 10 ? '0' : '') + x[0] + '</b><i>' + x[1] + '</i></span>';
    }).join(''));
    if (left === 0) dropMc();
  }
  // Window over (or never started): back to the regular price, without ?offer=mc.
  function dropMc() {
    var u = location.pathname + location.search.replace(/([?&])offer=mc\b&?/, '$1').replace(/[?&]$/, '') + location.hash;
    location.replace(u);
  }
  function init() {
    fill();
    if (!O.mcOffer) return;
    try {
      fetch('/api/mc', { credentials: 'same-origin', cache: 'no-store' }).then(function (r) { return r.json(); }).then(function (j) {
        if (!j || !j.priceActive) { dropMc(); return; }
        O.mcEnd = j.priceEnd; skew = Date.now() - (j.now || Date.now());
        fill(); if (O.onchange) O.onchange(); tick(); timer = setInterval(tick, 1000);
      }).catch(function () {});
    } catch (e) {}
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();

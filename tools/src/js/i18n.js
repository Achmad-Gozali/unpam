/* i18n.js - pengalih bahasa ID/EN (vanilla JS). Kamus EN (js/i18n-en.js) dimuat hanya saat bahasa Inggris dipilih.
   Teks sumber Indonesia dipakai sebagai kunci; node teks yang cocok diganti dengan terjemahannya. */
'use strict';
(function () {
    var lang = window.UT_LANG || 'id';
    function mark() {
        document.documentElement.lang = lang;
        document.querySelectorAll('a.lang-opt').forEach(function (a) {
            var on = a.getAttribute('data-lang') === lang;
            a.classList.toggle('is-active', on);
            if (on) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current');
        });
    }
    document.addEventListener('click', function (e) {
        var a = e.target.closest('a.lang-opt[data-lang]');
        if (!a) return;
        e.preventDefault();
        try { localStorage.setItem('ut_lang', a.getAttribute('data-lang')); } catch (x) { /* abaikan */ }
        location.reload();
    });
    mark();
    if (lang !== 'en') return;

    var ATTRS = ['placeholder', 'title', 'alt', 'aria-label', 'data-label'];
    var dict = null, patterns = null;
    var norm = function (s) { return s.replace(/\s+/g, ' ').trim(); };
    var esc = function (s) { return s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); };
    // Kunci berisi placeholder (mis. "Foto :name", ":count orang") dicocokkan sebagai pola; nilai tangkapan ikut diterjemahkan.
    function buildPatterns() {
        patterns = [];
        Object.keys(dict).forEach(function (k) {
            if (!/:[a-z_][a-z0-9_]*/i.test(k)) return;
            var names = [], src = k.split(/(:[a-z_][a-z0-9_]*)/i).map(function (p, i) {
                if (i % 2) { names.push(p); return '(.+?)'; }
                return esc(p);
            }).join('');
            patterns.push({ re: new RegExp('^' + src + '$'), names: names, out: dict[k], len: k.length });
        });
        patterns.sort(function (a, b) { return b.len - a.len; });
    }
    function tr(text, depth) {
        var k = norm(text);
        if (!k) return null;
        if (dict[k]) return dict[k];
        if (!patterns) buildPatterns();
        for (var i = 0; i < patterns.length; i++) {
            var m = k.match(patterns[i].re);
            if (!m) continue;
            var out = patterns[i].out;
            patterns[i].names.forEach(function (n, j) {
                var v = m[j + 1], t = (depth || 0) < 1 ? tr(v, 1) : null;
                out = out.split(n).join(t || v);
            });
            return out;
        }
        return null;
    }
    function node(n) {
        var v = n.nodeValue, t = tr(v);
        if (t && t !== norm(v)) n.nodeValue = v.replace(norm(v) === v.trim() ? v.trim() : v.trim(), t);
    }
    function walk(root) {
        if (!dict || !root) return;
        if (root.nodeType === 3) { node(root); return; }
        if (root.nodeType !== 1) return;
        var w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
            acceptNode: function (n) { var p = n.parentNode.nodeName; return (p === 'SCRIPT' || p === 'STYLE' || p === 'NOSCRIPT') ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT; }
        });
        var list = [], n; while ((n = w.nextNode())) list.push(n);
        list.forEach(node);
        var els = root.querySelectorAll ? root.querySelectorAll('[placeholder],[title],[alt],[aria-label],[data-label]') : [];
        Array.prototype.forEach.call(els, function (el) {
            ATTRS.forEach(function (a) { var v = el.getAttribute(a); if (v) { var t = tr(v); if (t) el.setAttribute(a, t); } });
        });
    }
    function run() {
        walk(document.body);
        var t = tr(document.title.replace(/ - UNPAM TRIP$/, ''));
        if (t) document.title = t + (/ - UNPAM TRIP$/.test(document.title) ? ' - UNPAM TRIP' : '');
        var m = document.querySelector('meta[name=description]');
        if (m) { var d = tr(m.content); if (d) m.content = d; }
        new MutationObserver(function (muts) {
            muts.forEach(function (mu) { mu.addedNodes.forEach(function (n) { walk(n); }); });
        }).observe(document.body, { childList: true, subtree: true });
    }
    var s = document.createElement('script');
    s.src = '/assets/js/i18n-en.js';
    s.onload = function () { dict = window.UT_EN || {}; run(); };
    document.head.appendChild(s);
})();

/* search.js - autocomplete / live search untuk kolom "Mau ke mana?" di Beranda (#s-q).
   Data: <script type="application/json" id="ut-search-data"> (dibuat tools/search_index.py dari tools/data.json).
   Cocok: awalan nama, awalan kata, dan sebagian teks; tanpa beda huruf besar/kecil & aksen. Navigasi: Atas/Bawah/Enter/Esc.
   Bila tidak ada rekomendasi yang dipilih, Enter tetap mengirim formulir seperti semula (open-trip.html?q=...). */
(function () {
    'use strict';
    var input = document.getElementById('s-q'), dataEl = document.getElementById('ut-search-data');
    if (!input || !dataEl) return;
    var items;
    try { items = JSON.parse(dataEl.textContent); } catch (e) { return; }
    var field = input.parentElement;
    var MAX = { d: 4, p: 6 };

    var norm = function (s) { return String(s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/&/g, ' dan ').replace(/\s+/g, ' ').trim(); };
    var esc = function (s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
    items.forEach(function (it) {
        it._n = norm(it.n); it._p = norm(it.p);
        it._x = norm((it.x || []).join(' | '));
    });

    // skor: makin kecil makin relevan; -1 = tidak cocok
    function score(it, q) {
        var wordStart = function (hay) { return (' ' + hay).indexOf(' ' + q) >= 0; };
        if (it._n.indexOf(q) === 0) return 0;
        if (wordStart(it._n)) return 1;
        if (q.length > 1 && it._n.indexOf(q) >= 0) return 2;
        if (wordStart(it._p)) return 3;
        if (wordStart(it._x)) return 4;
        if (q.length > 1 && (it._p.indexOf(q) >= 0 || it._x.indexOf(q) >= 0)) return 5;
        return -1;
    }
    function search(raw) {
        var q = norm(raw);
        if (!q) return { d: [], p: [] };
        var out = { d: [], p: [] };
        items.forEach(function (it, i) { var s = score(it, q); if (s >= 0) out[it.t].push({ it: it, s: s, i: i }); });
        ['d', 'p'].forEach(function (k) {
            out[k].sort(function (a, b) { return a.s - b.s || a.i - b.i; });
            out[k] = out[k].slice(0, MAX[k]);
        });
        return out;
    }
    function mark(text, raw) {
        var q = norm(raw), n = norm(text);
        // posisi di teks asli = posisi di versi normalisasi bila panjang sama (aksen dibuang 1:1, "&" diganti -> fallback tanpa sorot)
        if (!q || n.length !== text.length) return esc(text);
        var at = (' ' + n).indexOf(' ' + q);
        at = at >= 0 ? at : n.indexOf(q);
        if (at < 0) return esc(text);
        return esc(text.slice(0, at)) + '<mark>' + esc(text.slice(at, at + q.length)) + '</mark>' + esc(text.slice(at + q.length));
    }

    // ---- DOM ----
    var uid = 'ut-ac';
    var box = document.createElement('div');
    box.className = 'ac-panel'; box.id = uid + '-list'; box.setAttribute('role', 'listbox'); box.setAttribute('aria-label', T('acLabel', 'Rekomendasi pencarian')); box.hidden = true;
    field.appendChild(box);
    input.setAttribute('role', 'combobox'); input.setAttribute('aria-autocomplete', 'list'); input.setAttribute('aria-expanded', 'false'); input.setAttribute('aria-controls', box.id);
    var live = document.createElement('div'); live.className = 'visually-hidden'; live.setAttribute('aria-live', 'polite'); field.appendChild(live);

    var opts = [], active = -1, open = false;

    function setActive(i, scroll) {
        if (opts[active]) { opts[active].classList.remove('is-active'); opts[active].setAttribute('aria-selected', 'false'); }
        active = i;
        if (opts[i]) {
            opts[i].classList.add('is-active'); opts[i].setAttribute('aria-selected', 'true');
            input.setAttribute('aria-activedescendant', opts[i].id);
            if (scroll !== false) opts[i].scrollIntoView({ block: 'nearest' });
        } else input.removeAttribute('aria-activedescendant');
    }
    function show(v) {
        open = v; box.hidden = !v; input.setAttribute('aria-expanded', v ? 'true' : 'false');
        field.classList.toggle('ac-open', v);
        if (!v) { active = -1; input.removeAttribute('aria-activedescendant'); }
    }
    function row(r, raw, n) {
        var it = r.it, isD = it.t === 'd';
        return '<a class="ac-opt" role="option" aria-selected="false" id="' + uid + '-' + n + '" href="' + esc(it.u) + '">' +
            '<img src="' + esc(it.i) + '" alt="" width="44" height="44" decoding="async">' +
            '<span class="ac-txt"><span class="ac-name">' + mark(it.n, raw) + '</span>' +
            '<span class="ac-meta"><span class="ac-tag ac-tag--' + it.t + '">' + (isD ? T('acDest', 'Destinasi') : T('acTrip', 'Paket Open Trip')) + '</span><span class="ac-prov">' + esc(it.p) + '</span></span></span></a>';
    }
    // pastikan panel tidak terpotong tepi bawah layar (mis. ponsel kecil / papan ketik terbuka): gulir halaman secukupnya
    function keepInView() {
        var vv = window.visualViewport, vh = vv ? vv.height : window.innerHeight;
        var r = box.getBoundingClientRect(), f = field.getBoundingClientRect();
        var over = r.bottom - vh + 12;
        if (over > 0) window.scrollBy({ top: Math.max(0, Math.min(over, f.top - 12)), behavior: 'smooth' });
    }
    function render() {
        var raw = input.value;
        if (!norm(raw)) { show(false); live.textContent = ''; return; }
        var res = search(raw), html = '', n = 0;
        [['d', T('acDest', 'Destinasi')], ['p', T('acTrips', 'Paket Open Trip')]].forEach(function (g) {
            if (!res[g[0]].length) return;
            html += '<div class="ac-group" role="presentation">' + esc(g[1]) + '</div>';
            res[g[0]].forEach(function (r) { html += row(r, raw, n++); });
        });
        if (!n) html = '<div class="ac-empty" role="option" aria-disabled="true"><strong>' + T('acNone', 'Tidak ada hasil untuk') + ' &ldquo;' + esc(raw.trim()) + '&rdquo;</strong><span>' + T('acNoneHint', 'Coba kata lain, misalnya nama destinasi atau provinsi.') + '</span></div>';
        box.innerHTML = html;
        opts = Array.prototype.slice.call(box.querySelectorAll('a.ac-opt'));
        active = -1; show(true);
        keepInView();
        live.textContent = n ? T('acCount', ':n rekomendasi tersedia', { n: n }) : T('acNone', 'Tidak ada hasil untuk') + ' ' + raw.trim();
    }

    input.addEventListener('input', render);
    input.addEventListener('focus', function () { if (norm(input.value)) render(); });
    input.addEventListener('keydown', function (e) {
        var k = e.key;
        if (k === 'ArrowDown' || k === 'ArrowUp') {
            if (!open) { if (norm(input.value)) render(); else return; }
            if (!opts.length) return;
            e.preventDefault();
            var d = k === 'ArrowDown' ? 1 : -1;
            setActive(active < 0 ? (d > 0 ? 0 : opts.length - 1) : (active + d + opts.length) % opts.length);
        } else if (k === 'Enter') {
            if (open && opts[active]) { e.preventDefault(); location.href = opts[active].getAttribute('href'); }
        } else if (k === 'Escape') {
            if (open) { e.preventDefault(); e.stopPropagation(); show(false); }
        } else if (k === 'Tab') show(false);
    });
    box.addEventListener('mousemove', function (e) { var a = e.target.closest('a.ac-opt'); if (a) { var i = opts.indexOf(a); if (i !== active) setActive(i, false); } });
    box.addEventListener('mousedown', function (e) { e.preventDefault(); });   // jaga fokus di input saat klik
    document.addEventListener('click', function (e) { if (open && !field.contains(e.target)) show(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && open && !field.contains(document.activeElement)) show(false); });
    window.addEventListener('pageshow', function () { show(false); });
})();

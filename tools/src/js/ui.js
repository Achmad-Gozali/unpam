/* ui.js - komponen antarmuka dasar dengan JavaScript vanilla:
   collapse/accordion, dropdown, offcanvas, navbar mobile, helper terjemahan T().
   Atribut markup: data-toggle (collapse|dropdown|offcanvas), data-target, data-parent, data-dismiss. */
'use strict';

// ---------- Helper terjemahan (dipakai app.js & pages.js) ----------
window.UT_LANG = (function () { try { return localStorage.getItem('ut_lang') || 'id'; } catch (e) { return 'id'; } })();
window.UT_T = {
    id: {
        less: 'Lebih sedikit', more: 'Selengkapnya', pickProvince: 'Pilih Provinsi', nProvinces: ':n provinsi',
        showingSome: 'Menampilkan <b>:shown</b> dari :total destinasi', showingAll: 'Menampilkan semua <b>:total</b> destinasi',
        removeFilter: 'Hapus filter :label', play: 'Putar pergantian otomatis', pause: 'Jeda pergantian otomatis',
        startFrom: 'Mulai :price', payHint: 'Pilih salah satu metode pembayaran di atas untuk melanjutkan.', copied: 'Tersalin!',
        tripsFound: '<strong>:n</strong> trip ditemukan', showingRange: '· menampilkan :a–:b', pageOf: 'Halaman :p dari :n',
        prev: '&laquo; Sebelumnya', next: 'Berikutnya &raquo;', showingResults: 'Menampilkan <span class="fw-semibold">:a</span> sampai <span class="fw-semibold">:b</span> dari <span class="fw-semibold">:t</span> hasil',
        noResult: 'Tidak ada trip yang cocok', noResultHint: 'Coba ubah kata kunci atau atur ulang filter.', resetFilter: 'Atur ulang filter',
        expired: 'Waktu habis', seatsLeft: 'Sisa :n kursi', full: 'Penuh', people: ':n orang', payBtn: 'Bayar :amount (Simulasi)',
        acLabel: 'Rekomendasi pencarian', acDest: 'Destinasi', acTrip: 'Paket Open Trip', acTrips: 'Paket Open Trip', acNone: 'Tidak ada hasil untuk', acNoneHint: 'Coba kata lain, misalnya nama destinasi atau provinsi.', acCount: ':n rekomendasi tersedia'
    },
    en: {
        less: 'Show less', more: 'Read more', pickProvince: 'Choose Province', nProvinces: ':n provinces',
        showingSome: 'Showing <b>:shown</b> of :total destinations', showingAll: 'Showing all <b>:total</b> destinations',
        removeFilter: 'Remove filter :label', play: 'Play auto-advance', pause: 'Pause auto-advance',
        startFrom: 'From :price', payHint: 'Choose one of the payment methods above to continue.', copied: 'Copied!',
        tripsFound: '<strong>:n</strong> trips found', showingRange: '· showing :a–:b', pageOf: 'Page :p of :n',
        prev: '&laquo; Previous', next: 'Next &raquo;', showingResults: 'Showing <span class="fw-semibold">:a</span> to <span class="fw-semibold">:b</span> of <span class="fw-semibold">:t</span> results',
        noResult: 'No matching trips', noResultHint: 'Try changing your keywords or reset the filters.', resetFilter: 'Reset filters',
        expired: 'Time is up', seatsLeft: ':n seats left', full: 'Full', people: ':n people', payBtn: 'Pay :amount (Simulation)',
        acLabel: 'Search suggestions', acDest: 'Destination', acTrip: 'Open Trip package', acTrips: 'Open Trip packages', acNone: 'No results for', acNoneHint: 'Try another word, such as a destination or province name.', acCount: ':n suggestions available'
    }
};
window.T = function (key, fallback, vars) {
    var dict = window.UT_T[window.UT_LANG] || window.UT_T.id;
    var text = dict[key] != null ? dict[key] : (window.UT_T.id[key] != null ? window.UT_T.id[key] : (fallback || key));
    Object.keys(vars || {}).forEach(function (n) { text = text.split(':' + n).join(String(vars[n])); });
    return text;
};

(function () {
    var $ = function (s, r) { return (r || document).querySelector(s); };
    var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

    // ---------- Navbar: kelas is-scrolled ----------
    var nav = $('[data-nav]');
    if (nav) {
        var onScroll = function () {
            var y = window.pageYOffset || document.documentElement.scrollTop;
            if (y > 16) nav.classList.add('is-scrolled'); else if (y < 4) nav.classList.remove('is-scrolled');
        };
        window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
    }

    // ---------- Collapse / Accordion ----------
    function setCollapse(el, trigger, open) {
        if (!el) return;
        if (open) {
            el.classList.add('show');
            el.style.height = '0px'; el.classList.add('collapsing');
            el.style.height = el.scrollHeight + 'px';
            setTimeout(function () { el.classList.remove('collapsing'); el.style.height = ''; }, 280);
        } else {
            el.style.height = el.scrollHeight + 'px'; void el.offsetHeight;
            el.classList.add('collapsing'); el.style.height = '0px';
            setTimeout(function () { el.classList.remove('collapsing', 'show'); el.style.height = ''; }, 280);
        }
        $$('[data-toggle="collapse"][data-target="#' + el.id + '"]').forEach(function (b) {
            b.setAttribute('aria-expanded', open ? 'true' : 'false'); b.classList.toggle('collapsed', !open);
        });
        if (el.id === 'mainNav' && nav) nav.classList.toggle('is-open', open);
    }
    document.addEventListener('click', function (e) {
        var b = e.target.closest('[data-toggle="collapse"]');
        if (!b) return;
        var el = $(b.getAttribute('data-target'));
        if (!el || el.classList.contains('collapsing')) return;
        var open = !el.classList.contains('show');
        var parentSel = el.getAttribute('data-parent');
        if (open && parentSel) {
            $$('.collapse.show', $(parentSel)).forEach(function (o) { if (o !== el) setCollapse(o, null, false); });
        }
        setCollapse(el, b, open);
    });

    // ---------- Dropdown ----------
    function closeDropdowns(except) {
        $$('.dropdown-menu.show').forEach(function (m) {
            if (except && m === except) return;
            m.classList.remove('show');
            var t = m.parentElement.querySelector('[data-toggle="dropdown"]'); if (t) t.setAttribute('aria-expanded', 'false');
        });
    }
    document.addEventListener('click', function (e) {
        var t = e.target.closest('[data-toggle="dropdown"]');
        if (t) {
            var menu = t.parentElement.querySelector('.dropdown-menu');
            var open = !menu.classList.contains('show');
            closeDropdowns(open ? menu : null);
            menu.classList.toggle('show', open); t.setAttribute('aria-expanded', open ? 'true' : 'false');
            return;
        }
        if (!e.target.closest('.dropdown-menu')) closeDropdowns();
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeDropdowns(); });

    // ---------- Offcanvas ----------
    var backdrop = null;
    function offcanvas(el, open) {
        if (!el) return;
        if (open) {
            backdrop = backdrop || document.createElement('div'); backdrop.className = 'offcanvas-backdrop';
            document.body.appendChild(backdrop); void backdrop.offsetWidth; backdrop.classList.add('show');
            backdrop.onclick = function () { offcanvas(el, false); };
            el.classList.add('show'); document.body.style.overflow = 'hidden';
        } else {
            el.classList.remove('show'); document.body.style.overflow = '';
            if (backdrop) { var bd = backdrop; bd.classList.remove('show'); setTimeout(function () { if (bd.parentNode) bd.parentNode.removeChild(bd); }, 300); }
        }
    }
    document.addEventListener('click', function (e) {
        var t = e.target.closest('[data-toggle="offcanvas"]');
        if (t) { offcanvas($(t.getAttribute('data-target')), true); return; }
        var d = e.target.closest('[data-dismiss="offcanvas"]');
        if (d) offcanvas(d.closest('.offcanvas'), false);
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') $$('.offcanvas.show').forEach(function (o) { offcanvas(o, false); }); });
    window.UT_offcanvas = offcanvas;

    // tautan di menu mobile menutup menu
    $$('#mainNav a[href]').forEach(function (a) { a.addEventListener('click', function () { var m = $('#mainNav'); if (m && m.classList.contains('show') && !a.closest('[data-toggle]')) setCollapse(m, null, false); }); });
})();

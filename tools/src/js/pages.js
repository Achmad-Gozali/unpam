/* pages.js - fungsi khusus halaman (JavaScript vanilla):
   daftar Open Trip (cari/filter/urut/paginasi), pemesanan, checkout simulasi, invoice, Private Trip, tautan bagikan.
   Pengganti logika server (Laravel) pada website referensi; data disimpan di localStorage browser. */
'use strict';
(function () {
    var $ = function (s, r) { return (r || document).querySelector(s); };
    var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
    // URL bersih: /open-trip, /bookings/<paket>, /checkout, /invoice ... (tanpa .html; .html tetap dikenali bila dibuka langsung)
    var segs = location.pathname.replace(/\.html$/, '').split('/').filter(Boolean);
    var page = segs.length ? segs[segs.length - 1] : 'index';
    var section = segs.length > 1 ? segs[0] : '';
    var rp = function (n) { return 'Rp ' + Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, '.'); };
    var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
    var MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'Mei', 'Jun', 'Jul', 'Agu', 'Sep', 'Okt', 'Nov', 'Des'];
    var fmtDate = function (d) { return ('0' + d.getDate()).slice(-2) + ' ' + MONTHS[d.getMonth()] + ' ' + d.getFullYear(); };
    var fmtDateTime = function (d) { return fmtDate(d) + ', ' + ('0' + d.getHours()).slice(-2) + '.' + ('0' + d.getMinutes()).slice(-2); };
    var store = {
        get: function (k, def) { try { var v = localStorage.getItem(k); return v ? JSON.parse(v) : def; } catch (e) { return def; } },
        set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* penyimpanan penuh/dinonaktifkan */ } }
    };
    var bookings = function () { return store.get('ut_bookings', {}); };
    var saveBooking = function (b) { var all = bookings(); all[b.code] = b; store.set('ut_bookings', all); };
    var genCode = function (prefix) { var c = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789', s = ''; for (var i = 0; i < 8; i++) s += c[Math.floor(Math.random() * c.length)]; return prefix + '-' + s; };

    // ---------- Tautan bagikan artikel (alamat halaman sebenarnya) ----------
    $$('a[href*="127.0.0.1%3A"]').forEach(function (a) {
        a.href = a.href.replace(/http%3A%2F%2F127\.0\.0\.1%3A\d+%2F[^&"']*/, encodeURIComponent(location.href.split('#')[0]));
    });
    $$('[data-copy-link]').forEach(function (b) { b.setAttribute('data-copy-link', location.href.split('#')[0]); });

    // ======================================================================
    // DAFTAR OPEN TRIP
    // ======================================================================
    if (page === 'open-trip') (function () {
        var cards = $$('a[data-trip]');
        if (!cards.length) return;
        var grid = cards[0].parentElement;
        var PER = 9;
        var forms = $$('form.trip-filters');
        var search = $('#tripSearchForm');
        var pagerBox = $('nav.trip-pager');
        var countEl = $('.trip-count');
        var sortSel = $('#sortSel');
        var state = { q: '', category: [], province: [], duration: [], price_min: null, price_max: null, date: '', sort: 'populer', page: 1 };

        function readUrl() {
            var p = new URLSearchParams(location.search);
            state.q = (p.get('q') || '').trim();
            ['category', 'province', 'duration'].forEach(function (k) { state[k] = p.getAll(k + '[]').concat(p.getAll(k)); });
            state.price_min = p.get('price_min') !== null && p.get('price_min') !== '' && !isNaN(p.get('price_min')) ? +p.get('price_min') : null;
            state.price_max = p.get('price_max') !== null && p.get('price_max') !== '' && !isNaN(p.get('price_max')) ? +p.get('price_max') : null;
            state.date = /^\d{4}-\d{2}-\d{2}$/.test(p.get('date') || '') ? p.get('date') : '';
            state.sort = ['populer', 'termurah', 'termahal', 'terbaru', 'rating'].indexOf(p.get('sort')) >= 0 ? p.get('sort') : 'populer';
            state.page = Math.max(1, parseInt(p.get('page'), 10) || 1);
        }
        function writeUrl(push) {
            var p = new URLSearchParams();
            if (state.q) p.set('q', state.q);
            ['category', 'province', 'duration'].forEach(function (k) { state[k].forEach(function (v) { p.append(k + '[]', v); }); });
            if (state.price_min !== null) p.set('price_min', state.price_min);
            if (state.price_max !== null) p.set('price_max', state.price_max);
            if (state.date) p.set('date', state.date);
            if (state.sort !== 'populer') p.set('sort', state.sort);
            if (state.page > 1) p.set('page', state.page);
            var qs = p.toString();
            var url = location.pathname + (qs ? '?' + qs : '');
            try { history[push ? 'pushState' : 'replaceState'](null, '', url); } catch (e) { /* file:// */ }
        }
        function syncForms() {
            forms.forEach(function (f) {
                $$('input[type=checkbox]', f).forEach(function (c) {
                    var k = c.name.replace('[]', ''); c.checked = state[k].indexOf(c.value) >= 0;
                });
                var mn = $('[name=price_min]', f), mx = $('[name=price_max]', f), dt = $('[name=date]', f), sort = $('[name=sort]', f), rg = $('[data-range-for]', f);
                if (mn) mn.value = state.price_min === null ? '' : state.price_min;
                if (mx) mx.value = state.price_max === null ? '' : state.price_max;
                if (rg) rg.value = state.price_max === null ? rg.max : state.price_max;
                if (dt) dt.value = state.date;
                if (sort) sort.value = state.sort;
            });
            if (search) { $('[name=q]', search).value = state.q; }
            if (sortSel) sortSel.value = state.sort;
        }
        function readForm(f) {
            ['category', 'province', 'duration'].forEach(function (k) {
                state[k] = $$('input[name="' + k + '[]"]:checked', f).map(function (c) { return c.value; });
            });
            var mn = $('[name=price_min]', f).value, mx = $('[name=price_max]', f).value;
            state.price_min = mn !== '' && !isNaN(mn) ? +mn : null;
            state.price_max = mx !== '' && !isNaN(mx) ? +mx : null;
            state.date = $('[name=date]', f).value || '';
        }
        function matches(c) {
            var d = c.dataset, price = +d.price;
            if (state.q && d.search.indexOf(state.q.toLowerCase()) < 0) return false;
            if (state.category.length && state.category.indexOf(d.category) < 0) return false;
            if (state.province.length && state.province.indexOf(d.province) < 0) return false;
            if (state.duration.length) {
                var days = +d.days;
                if (!state.duration.some(function (x) { return x === '4plus' ? days >= 4 : +x === days; })) return false;
            }
            if (state.price_min !== null && price < state.price_min) return false;
            if (state.price_max !== null && price > state.price_max) return false;
            if (state.date && !(d.dates || '').split(',').some(function (x) { return x && x >= state.date; })) return false;
            return true;
        }
        var SORTERS = {
            populer: function (a, b) { return (+b.dataset.views - +a.dataset.views) || (+b.dataset.reviews - +a.dataset.reviews); },
            termurah: function (a, b) { return +a.dataset.price - +b.dataset.price; },
            termahal: function (a, b) { return +b.dataset.price - +a.dataset.price; },
            terbaru: function (a, b) { return b.dataset.created.localeCompare(a.dataset.created) || (+b.dataset.id - +a.dataset.id); },
            rating: function (a, b) { return (+b.dataset.rating - +a.dataset.rating) || (+b.dataset.reviews - +a.dataset.reviews); }
        };
        function pageLink(p, label, cls, aria) {
            return '<li class="page-item ' + (cls || '') + '"><a class="page-link" href="#" data-page="' + p + '"' + (aria ? ' aria-label="' + aria + '"' : '') + '>' + label + '</a></li>';
        }
        function render(scroll) {
            var list = cards.filter(matches).sort(SORTERS[state.sort]);
            var total = list.length, last = Math.max(1, Math.ceil(total / PER));
            if (state.page > last) state.page = last;
            var from = (state.page - 1) * PER, to = Math.min(total, from + PER);
            cards.forEach(function (c) { c.classList.add('d-none'); });
            list.forEach(function (c, i) { grid.appendChild(c); c.classList.toggle('d-none', i < from || i >= to); });
            var empty = $('#tripEmpty');
            if (!total) {
                if (!empty) {
                    empty = document.createElement('div'); empty.id = 'tripEmpty'; empty.className = 'empty-state';
                    empty.innerHTML = '<i class="fa-solid fa-compass"></i><h3 class="h5">Belum ada trip yang cocok</h3><p class="text-muted">Coba ubah kata kunci, longgarkan rentang harga, atau hapus beberapa filter.</p><a href="/open-trip" class="btn btn-primary" data-reset-all>Atur ulang filter</a>';
                    grid.parentElement.insertBefore(empty, pagerBox);
                }
                empty.classList.remove('d-none');
            } else if (empty) empty.classList.add('d-none');
            if (countEl) countEl.innerHTML = '<strong>' + total + '</strong> trip ditemukan' + (total ? ' <span>· menampilkan ' + (from + 1) + '–' + to + '</span>' : '');
            // paginasi
            if (last <= 1) { pagerBox.innerHTML = ''; }
            else {
                var cur = state.page, nums = [];
                for (var i = 1; i <= last; i++) { if (last <= 7 || i === 1 || i === last || Math.abs(i - cur) <= 1) nums.push(i); else if (nums[nums.length - 1] !== '…') nums.push('…'); }
                var items = (cur > 1 ? pageLink(cur - 1, '&lsaquo;', '', 'Sebelumnya') : '<li class="page-item disabled"><span class="page-link">&lsaquo;</span></li>');
                nums.forEach(function (n) { items += n === '…' ? '<li class="page-item disabled"><span class="page-link">…</span></li>' : (n === cur ? '<li class="page-item active" aria-current="page"><span class="page-link">' + n + '</span></li>' : pageLink(n, n)); });
                items += (cur < last ? pageLink(cur + 1, '&rsaquo;', '', 'Berikutnya') : '<li class="page-item disabled"><span class="page-link">&rsaquo;</span></li>');
                pagerBox.innerHTML = '<p class="small text-muted text-center mb-2">Halaman ' + cur + ' dari ' + last + '</p><div class="d-flex justify-content-center"><nav><ul class="pagination">' + items + '</ul></nav></div>';
            }
            syncForms();
            if (scroll) { var top = grid.parentElement.getBoundingClientRect().top + window.pageYOffset - 130; window.scrollTo({ top: Math.max(0, top), behavior: 'smooth' }); }
        }
        function apply(push, scroll) { writeUrl(push); render(scroll); }

        forms.forEach(function (f) {
            f.addEventListener('submit', function (e) { e.preventDefault(); readForm(f); state.page = 1; apply(true, false); var oc = f.closest('.offcanvas'); if (oc && window.UT_offcanvas) window.UT_offcanvas(oc, false); });
            var reset = $('.filter-actions a', f);
            if (reset) reset.addEventListener('click', function (e) { e.preventDefault(); state.category = []; state.province = []; state.duration = []; state.price_min = state.price_max = null; state.date = ''; state.q = ''; state.page = 1; apply(true, false); });
            $$('[data-range-for]', f).forEach(function (r) { r.addEventListener('input', function () { var i = document.getElementById(r.dataset.rangeFor); if (i) i.value = r.value; }); });
        });
        if (search) {
            search.addEventListener('submit', function (e) { e.preventDefault(); state.q = $('[name=q]', search).value.trim(); state.sort = sortSel.value; state.page = 1; apply(true, false); });
            sortSel.removeAttribute('onchange');
            sortSel.addEventListener('change', function () { state.sort = sortSel.value; state.page = 1; apply(true, false); });
        }
        document.addEventListener('click', function (e) {
            var pl = e.target.closest('[data-page]');
            if (pl) { e.preventDefault(); state.page = +pl.dataset.page; apply(true, true); return; }
            var ra = e.target.closest('[data-reset-all]');
            if (ra) { e.preventDefault(); state.category = []; state.province = []; state.duration = []; state.price_min = state.price_max = null; state.date = ''; state.q = ''; state.page = 1; apply(true, false); }
        });
        window.addEventListener('popstate', function () { readUrl(); render(false); });
        readUrl(); render(false);
    })();

    // ======================================================================
    // PEMESANAN (/bookings/<slug>)
    // ======================================================================
    if (section === 'bookings') (function () {
        var form = $('#bookingForm');
        if (!form) return;
        var slug = page;
        var p = new URLSearchParams(location.search);
        var sched = p.get('schedule'), people = parseInt(p.get('people'), 10);
        var radio = sched ? $('input[name="schedule_id"][value="' + CSS.escape(sched) + '"]', form) : null;
        if (radio) { radio.checked = true; radio.dispatchEvent(new Event('change', { bubbles: true })); }
        var q = $('#participants_count');
        if (people > 1) { q.value = people; q.dispatchEvent(new Event('input', { bubbles: true })); }
        form.removeAttribute('action');
        var seats = function () { return store.get('ut_seats', {}); };
        // sisa kursi dikurangi pesanan di browser ini (simulasi kuota)
        var units = JSON.parse(form.dataset.units), remain = JSON.parse(form.dataset.remain);
        var used = seats();
        $$('input[name="schedule_id"]', form).forEach(function (r) {
            var left = Math.max(0, (remain[r.value] || 0) - (used[r.value] || 0));
            var qEl = r.closest('label').querySelector('.quota');
            if (qEl && left !== remain[r.value]) qEl.textContent = qEl.textContent.replace(/Sisa \d+ kursi/, left > 0 ? 'Sisa ' + left + ' kursi' : 'Penuh');
            if (left <= 0) { r.disabled = true; r.checked = false; r.closest('label').classList.add('disabled'); }
            remain[r.value] = left;
        });
        form.dataset.remain = JSON.stringify(remain);
        var firstOpen = $('input[name="schedule_id"]:not(:disabled)', form);
        if (firstOpen && !$('input[name="schedule_id"]:checked', form)) { firstOpen.checked = true; firstOpen.dispatchEvent(new Event('change', { bubbles: true })); }

        function showErr(list) {
            var box = $('#bookingErr');
            if (!box) { box = document.createElement('div'); box.id = 'bookingErr'; box.className = 'alert alert-danger'; box.setAttribute('role', 'alert'); form.parentElement.insertBefore(box, form); }
            box.innerHTML = list.map(function (m) { return '<div>' + esc(m) + '</div>'; }).join('');
            box.scrollIntoView({ behavior: 'smooth', block: 'center' });
        }
        form.addEventListener('submit', function (e) {
            e.preventDefault();
            var errs = [];
            $$('.is-invalid', form).forEach(function (x) { x.classList.remove('is-invalid'); });
            var bad = function (el, msg) { el.classList.add('is-invalid'); errs.push(msg); };
            var name = $('#contact_name'), email = $('#contact_email'), phone = $('#contact_phone');
            if (!name.value.trim()) bad(name, 'Nama lengkap wajib diisi.');
            if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value.trim())) bad(email, 'Format email tidak valid.');
            if (!/^[0-9+\-\s()]{8,20}$/.test(phone.value.trim())) bad(phone, 'Nomor WhatsApp tidak valid (8–20 digit).');
            var chosen = $('input[name="schedule_id"]:checked', form);
            if (!chosen) errs.push('Pilih salah satu jadwal keberangkatan.');
            var n = parseInt(q.value, 10) || 1;
            var parts = [];
            $$('[data-row]', form).forEach(function (row, i) {
                if (i >= n) return;
                var nm = $('input[name$="[name]"]', row);
                if (!nm.value.trim()) bad(nm, 'Nama peserta ' + (i + 1) + ' wajib diisi.');
                parts.push({ name: nm.value.trim(), gender: $('select', row).value, id_number: $('input[name$="[id_number]"]', row).value.trim() });
            });
            if (!$('#agree').checked) { $('#agree').classList.add('is-invalid'); errs.push('Kamu perlu menyetujui syarat & ketentuan.'); }
            if (chosen && n > (remain[chosen.value] || 0)) errs.push('Kuota jadwal ini tidak mencukupi untuk ' + n + ' peserta.');
            if (errs.length) { showErr(errs); return; }
            var d = $('.booking-card');
            var now = new Date(), exp = new Date(now.getTime() + 12 * 3600000);
            var rec = {
                code: genCode('UT'), slug: slug, tripName: $('h3', d).textContent.trim(), image: $('img', d).getAttribute('src'),
                meta: $('.small.text-muted', d).textContent.trim(), scheduleId: chosen.value,
                dateLabel: chosen.closest('label').querySelector('.s-date').firstChild.textContent.trim(),
                unit: units[chosen.value], qty: n, total: units[chosen.value] * n,
                contact: { name: name.value.trim(), email: email.value.trim().toLowerCase(), phone: phone.value.trim() },
                participants: parts, notes: $('#notes').value.trim(), status: 'pending',
                createdAt: now.toISOString(), expiresAt: exp.toISOString(), payment: null
            };
            var s = seats(); s[chosen.value] = (s[chosen.value] || 0) + n; store.set('ut_seats', s);
            saveBooking(rec);
            location.href = '/checkout?code=' + rec.code;
        });
    })();

    // ======================================================================
    // CHECKOUT SIMULASI (/checkout)
    // ======================================================================
    var METHODS = [
        { group: 'Virtual Account', items: [
            { key: 'bca_va', label: 'BCA Virtual Account', hint: 'Biaya layanan Rp 4.000', fee: 4000, icon: 'fa-building-columns' },
            { key: 'mandiri_va', label: 'Mandiri Virtual Account', hint: 'Biaya layanan Rp 4.000', fee: 4000, icon: 'fa-building-columns' }] },
        { group: 'QRIS & E-Wallet', items: [
            { key: 'qris', label: 'QRIS', hint: 'Semua aplikasi bank & e-wallet', fee: 0, icon: 'fa-qrcode' },
            { key: 'gopay', label: 'GoPay', hint: 'Biaya layanan 2%', pct: 2, icon: 'fa-wallet' },
            { key: 'ovo', label: 'OVO', hint: 'Biaya layanan 2%', pct: 2, icon: 'fa-wallet' }] }
    ];
    var STATUS = { pending: ['Menunggu Pembayaran', 'st--pending', 'fa-hourglass-half'], paid: ['Lunas', 'st--paid', 'fa-circle-check'], expired: ['Kedaluwarsa', 'st--expired', 'fa-clock'] };
    function badge(st) { var s = STATUS[st] || STATUS.pending; return '<span class="st-badge ' + s[1] + '"><i class="fa-solid ' + s[2] + '"></i>' + s[0] + '</span>'; }
    function effStatus(b) { return b.status === 'pending' && new Date(b.expiresAt) < new Date() ? 'expired' : b.status; }
    function notFound(main, title) {
        main.innerHTML = '<div class="container py-5 mt-5 text-center"><div class="empty-state"><i class="fa-solid fa-receipt"></i><h1 class="h3">' + title + '</h1><p class="text-muted">Pesanan disimpan di browser tempat kamu memesan. Pastikan kode benar dan gunakan browser yang sama.</p><a href="/open-trip" class="btn btn-primary">Jelajahi Open Trip</a></div></div>';
    }
    function banner(title, sub) {
        return '<section class="page-banner" style="padding-bottom:36px;background-image:url(\'/assets/images/hero/detail.webp\')"><div class="container"><nav aria-label="breadcrumb"><ol class="breadcrumb"><li class="breadcrumb-item"><a href="/">Beranda</a></li><li class="breadcrumb-item active" aria-current="page">Pembayaran</li></ol></nav><h1>' + title + '</h1><p>' + sub + '</p></div></section>';
    }

    if (page === 'checkout') (function () {
        var main = $('#main'), code = new URLSearchParams(location.search).get('code');
        var b = code && bookings()[code];
        if (!b) { main.innerHTML = banner('Pesanan tidak ditemukan', 'Kode pesanan tidak dikenali.'); notFound($('#main').appendChild(document.createElement('div')), 'Pesanan tidak ditemukan'); return; }
        var st = effStatus(b);
        if (st === 'paid') { location.replace('/invoice?code=' + b.code); return; }
        var fee = 0, chosen = null;
        var groupsHtml = METHODS.map(function (g) {
            return '<div class="fw-bold small text-uppercase text-muted mt-3 mb-2" style="letter-spacing:.1em">' + g.group + '</div><div class="row g-2">' + g.items.map(function (m) {
                var f = m.fee != null ? m.fee : Math.round(b.total * m.pct / 100);
                return '<div class="col-sm-6"><input type="radio" class="pay-radio" name="payment_method" id="pm-' + m.key + '" value="' + m.key + '" data-fee="' + f + '" data-label="' + esc(m.label) + '"' + (st !== 'pending' ? ' disabled' : '') + '><label class="pay-card" for="pm-' + m.key + '"><i class="fa-solid ' + m.icon + '"></i><span><strong>' + m.label + '</strong><small>' + m.hint + '</small></span><i class="fa-solid fa-circle-check tick"></i></label></div>';
            }).join('') + '</div>';
        }).join('');
        main.innerHTML = banner('Selesaikan Pembayaran', 'Kode pesanan <strong class="text-warning">' + b.code + '</strong> — simpan kode ini untuk membuka invoice kapan saja.') +
            '<div class="container py-4 py-lg-5"><ol class="steps mb-4"><li class="done"><span><i class="fa-solid fa-check"></i></span> Data Pemesan</li><li class="active"><span>2</span> Pembayaran</li><li><span>3</span> Invoice</li></ol>' +
            '<div class="sim-note"><i class="fa-solid fa-flask me-2"></i><strong>Simulasi pembayaran — data demo.</strong> Tidak ada uang sungguhan yang diproses dan tidak ada data kartu yang disimpan.</div>' +
            '<div class="row g-4"><div class="col-lg-8">' +
            (st === 'expired' ? '<div class="alert alert-warning">Batas waktu pembayaran telah habis, pesanan ini kedaluwarsa. Silakan buat pesanan baru.</div>' : '') +
            '<div class="countdown-card' + (st === 'expired' ? ' expired' : '') + '"><div><small>Batas waktu pembayaran</small><div class="fw-bold">' + fmtDateTime(new Date(b.expiresAt)) + ' WIB</div></div><div class="timer" id="countdown" aria-live="polite">--:--:--</div></div>' +
            '<form id="payForm" novalidate><section class="form-card"><h2><span class="num"><i class="fa-solid fa-credit-card"></i></span> Pilih metode pembayaran</h2>' + groupsHtml + '<div id="payErr" class="text-danger small mt-2" hidden></div></section>' +
            '<button type="submit" class="btn btn-primary btn-lg px-5" id="payBtn"' + (st !== 'pending' ? ' disabled' : '') + '>Bayar ' + rp(b.total) + ' (Simulasi)</button></form></div>' +
            '<aside class="col-lg-4"><div class="sticky-side"><div class="booking-card"><img src="' + esc(b.image) + '" alt="' + esc(b.tripName) + '" class="w-100" style="aspect-ratio:16/9;object-fit:cover"><div class="bk-body"><h3 class="h6 fw-bold">' + esc(b.tripName) + '</h3>' +
            '<div class="status-line"><span>Status pesanan</span>' + badge(st) + '</div><div class="bk-row"><span>Jadwal</span><span>' + esc(b.dateLabel) + '</span></div><div class="bk-row"><span>Pemesan</span><span>' + esc(b.contact.name) + '</span></div><div class="bk-row"><span>Peserta</span><span>' + b.qty + ' orang</span></div><div class="bk-row"><span>Harga / orang</span><span>' + rp(b.unit) + '</span></div>' +
            '<div class="bk-row" id="feeRow" hidden><span>Biaya layanan</span><span id="feeVal"></span></div>' +
            '<div class="d-flex justify-content-between align-items-baseline pt-3"><strong>Total</strong><span class="price fs-4" id="grandTotal">' + rp(b.total) + '</span></div><ul class="small text-muted mt-3 mb-0 ps-3">' + b.participants.map(function (x) { return '<li>' + esc(x.name) + '</li>'; }).join('') + '</ul></div></div></div></aside></div></div>';
        // hitung mundur
        var box = $('.countdown-card'), out = $('#countdown'), end = new Date(b.expiresAt).getTime(), pad = function (n) { return ('0' + n).slice(-2); };
        (function tick() {
            var d = Math.max(0, end - Date.now());
            out.textContent = pad(Math.floor(d / 3600000)) + ':' + pad(Math.floor(d % 3600000 / 60000)) + ':' + pad(Math.floor(d % 60000 / 1000));
            if (d === 0) { out.textContent = T('expired', 'Waktu habis'); box.classList.add('expired'); if (st === 'pending') { setTimeout(function () { location.reload(); }, 1200); return; } }
            else setTimeout(tick, 1000);
        })();
        var f = $('#payForm'), btn = $('#payBtn');
        var hint = document.createElement('p'); hint.className = 'small text-muted mt-2 mb-0'; hint.id = 'payHint';
        hint.textContent = T('payHint', 'Pilih salah satu metode pembayaran di atas untuk melanjutkan.');
        btn.after(hint); btn.setAttribute('aria-describedby', 'payHint'); btn.disabled = true;
        $$('.pay-radio', f).forEach(function (r) {
            r.addEventListener('change', function () {
                fee = +r.dataset.fee; chosen = r; btn.disabled = false; hint.hidden = true;
                $('#feeRow').hidden = fee === 0; $('#feeVal').textContent = rp(fee);
                $('#grandTotal').textContent = rp(b.total + fee);
                btn.textContent = 'Bayar ' + rp(b.total + fee) + ' (Simulasi)';
            });
        });
        f.addEventListener('submit', function (e) {
            e.preventDefault();
            if (!chosen) return;
            var live = bookings()[b.code];
            if (new Date(live.expiresAt) < new Date()) { location.reload(); return; }
            btn.disabled = true; btn.innerHTML = '<i class="fa-solid fa-spinner fa-spin me-2"></i>Memproses…';
            setTimeout(function () {
                live.status = 'paid'; live.paidAt = new Date().toISOString();
                live.payment = { method: chosen.value, label: chosen.dataset.label, fee: fee, ref: genCode('SIM') };
                saveBooking(live);
                location.href = '/invoice?code=' + live.code;
            }, 900);
        });
    })();

    // ======================================================================
    // INVOICE (/invoice)
    // ======================================================================
    if (page === 'invoice') (function () {
        var main = $('#main'), code = new URLSearchParams(location.search).get('code');
        var b = code && bookings()[code];
        var nav = $('[data-nav]'); if (nav) nav.classList.remove('ut-nav--overlay');
        if (!b) { notFound(main, 'Invoice tidak ditemukan'); return; }
        var st = effStatus(b), pay = b.payment, fee = pay ? pay.fee : 0;
        var num = 'INV/' + new Date(b.createdAt).getFullYear() + '/' + b.code.replace('UT-', '');
        var statusPanel = st === 'paid'
            ? '<div class="status-panel st--paid"><div>' + badge('paid') + '</div><p class="mb-0">Pembayaran diterima' + (b.paidAt ? ' pada ' + fmtDateTime(new Date(b.paidAt)) + ' WIB' : '') + '. Terima kasih, sampai jumpa di titik kumpul!</p></div>'
            : st === 'expired' ? '<div class="status-panel st--expired"><div>' + badge('expired') + '</div><p class="mb-0">Batas waktu pembayaran telah lewat. Silakan buat pesanan baru.</p></div>'
            : '<div class="status-panel st--pending"><div>' + badge('pending') + '</div><p class="mb-0">Selesaikan pembayaran sebelum ' + fmtDateTime(new Date(b.expiresAt)) + ' WIB agar kursi tetap tersimpan.</p></div>';
        main.innerHTML = '<div class="invoice-page"><div class="container py-5 mt-5">' +
            '<div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-3 no-print"><div><h1 class="h3 mb-0">Invoice Pemesanan</h1><small class="text-muted">Simpan kode <strong>' + b.code + '</strong> untuk membuka invoice ini lagi (tersimpan di browser ini).</small></div>' +
            '<div class="d-flex gap-2">' + (st === 'pending' ? '<a href="/checkout?code=' + b.code + '" class="btn btn-primary"><i class="fa-solid fa-credit-card me-1"></i>Bayar sekarang</a>' : '') + '<button type="button" class="btn btn-outline-primary" onclick="window.print()"><i class="fa-solid fa-print me-1"></i>Cetak / Simpan PDF</button></div></div>' +
            '<article class="invoice"><header class="inv-head"><div><span class="brand on-dark brand--form"><span class="brand-logo"><img src="/assets/images/logo/logo-unpam-xs.webp" alt="Logo Universitas Pamulang — UNPAM TRIP" width="1280" height="960"></span><span class="brand-name">UNPAM<small>TRIP</small></span></span><div class="small mt-2 opacity-75">Universitas Pamulang, Tangerang Selatan<br>halo@unpamtrip.com</div></div><div class="text-end"><div class="inv-title">INVOICE</div><div class="fw-bold">' + num + '</div></div></header>' +
            '<div class="inv-body">' + statusPanel + '<div class="row g-4 mb-4"><div class="col-sm-6"><div class="inv-label">Ditagihkan kepada</div><strong>' + esc(b.contact.name) + '</strong><br>' + esc(b.contact.email) + '<br>' + esc(b.contact.phone) + '</div>' +
            '<div class="col-sm-6 text-sm-end"><div class="inv-label">Detail</div>Kode pesanan: <strong>' + b.code + '</strong><br>Tanggal: ' + fmtDateTime(new Date(b.createdAt)) + '<br>' + (b.paidAt ? 'Dibayar: ' + fmtDateTime(new Date(b.paidAt)) + '<br>' : '') + (pay ? 'Metode: ' + esc(pay.label) + '<br>Ref: ' + pay.ref : '') + '</div></div>' +
            '<div class="table-responsive"><table class="table inv-table inv-stack align-middle"><thead><tr><th>Paket perjalanan</th><th class="text-end">Harga</th><th class="text-center">Peserta</th><th class="text-end">Subtotal</th></tr></thead><tbody><tr><td class="inv-pkg"><strong>' + esc(b.tripName) + '</strong><br><small class="text-muted">' + esc(b.meta) + '<br>Berangkat ' + esc(b.dateLabel) + '</small></td><td class="text-end" data-label="Harga / orang">' + rp(b.unit) + '</td><td class="text-center" data-label="Peserta">' + b.qty + '</td><td class="text-end" data-label="Subtotal">' + rp(b.total) + '</td></tr></tbody><tfoot>' +
            (fee > 0 ? '<tr><td colspan="3" class="text-end">Subtotal pesanan</td><td class="text-end">' + rp(b.total) + '</td></tr><tr><td colspan="3" class="text-end">Biaya layanan (' + esc(pay.label) + ')</td><td class="text-end">' + rp(fee) + '</td></tr><tr><th colspan="3" class="text-end">Total dibayar</th><th class="text-end fs-5">' + rp(b.total + fee) + '</th></tr>' : '<tr><th colspan="3" class="text-end">Total</th><th class="text-end fs-5">' + rp(b.total) + '</th></tr>') +
            '</tfoot></table></div><div class="inv-label mt-3">Daftar peserta</div><ol class="mb-4">' + b.participants.map(function (x) { return '<li>' + esc(x.name) + ' <span class="text-muted">(' + (x.gender === 'P' ? 'Perempuan' : 'Laki-laki') + (x.id_number ? ', ' + esc(x.id_number) : '') + ')</span></li>'; }).join('') + '</ol>' +
            (b.notes ? '<div class="inv-label">Catatan</div><p>' + esc(b.notes) + '</p>' : '') +
            '<div class="inv-foot">Dokumen ini dihasilkan oleh sistem akademik UNPAM TRIP. Pembayaran bersifat simulasi (data uji), bukan bukti pembayaran yang sah.</div></div></article>' +
            '<div class="text-center mt-4 no-print"><a href="/open-trip" class="btn btn-outline-primary">Jelajahi trip lainnya</a></div></div></div>';
    })();

    // ======================================================================
    // PRIVATE TRIP (form permintaan penawaran)
    // ======================================================================
    var pf = $('#pt-name') && $('#pt-name').closest('form');
    if (pf) {
        pf.removeAttribute('action');
        pf.addEventListener('submit', function (e) {
            e.preventDefault();
            var errs = [], bad = function (el, m) { el.classList.add('is-invalid'); errs.push(m); };
            $$('.is-invalid', pf).forEach(function (x) { x.classList.remove('is-invalid'); });
            var name = $('#pt-name'), phone = $('#pt-phone'), email = $('#pt-email'), people = $('#pt-people'), date = $('#pt-date');
            if (!name.value.trim()) bad(name, 'Nama lengkap wajib diisi.');
            if (!/^[0-9+\-\s()]{8,20}$/.test(phone.value.trim())) bad(phone, 'Nomor WhatsApp tidak valid.');
            if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value.trim())) bad(email, 'Format email tidak valid.');
            var n = parseInt(people.value, 10);
            if (!(n >= 2)) bad(people, 'Private trip minimal 2 peserta.'); else if (n > 50) bad(people, 'Maksimal 50 peserta per permintaan. Untuk rombongan lebih besar, hubungi kami lewat WhatsApp.');
            if (date.value && new Date(date.value) < new Date(new Date().toDateString())) bad(date, 'Tanggal tidak boleh di masa lalu.');
            var old = $('[data-pt-alert]');
            if (old) old.remove();
            var al = document.createElement('div'); al.setAttribute('data-pt-alert', ''); al.setAttribute('role', errs.length ? 'alert' : 'status');
            if (errs.length) { al.className = 'alert alert-danger'; al.innerHTML = errs.map(function (m) { return '<div>' + esc(m) + '</div>'; }).join(''); }
            else {
                var code = genCode('PT'), all = store.get('ut_inquiries', []);
                all.push({ code: code, name: name.value.trim(), phone: phone.value.trim(), email: email.value.trim(), trip: ($('#pt-trip') || {}).value || '', participants: n, travel_date: date.value, notes: ($('#pt-notes') || {}).value || '', at: new Date().toISOString() });
                store.set('ut_inquiries', all);
                al.className = 'alert alert-success'; al.innerHTML = '<i class="fa-solid fa-circle-check me-1"></i>Permintaan terkirim. Kode permintaanmu: ' + code + '. Tim kami akan menghubungimu untuk menyiapkan penawaran.';
                pf.reset();
            }
            pf.parentElement.insertBefore(al, pf); al.scrollIntoView({ behavior: 'smooth', block: 'center' });
        });
    }

    // ======================================================================
    // FORM PENCARIAN BERANDA -> daftar Open Trip (q, date, people)
    // ======================================================================
    $$('form[action$="/open-trip"]').forEach(function (f) {
        f.addEventListener('submit', function () { $$('input,select', f).forEach(function (el) { if (el.name === 'people' || el.value === '') el.disabled = true; }); });
    });
})();

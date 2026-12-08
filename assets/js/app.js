
document.addEventListener('DOMContentLoaded', () => {
    // "Selengkapnya"
    document.querySelectorAll('[data-readmore]').forEach((btn) => {
        const target = document.querySelector(btn.dataset.readmore);
        if (!target) return;
        if (target.scrollHeight <= target.clientHeight + 4) {
            btn.classList.add('d-none');
            target.classList.add('expanded');
            return;
        }
        btn.addEventListener('click', () => {
            const open = target.classList.toggle('expanded');
            btn.textContent = open ? T('less', 'Lebih sedikit') : T('more', 'Selengkapnya');
        });
    });

    // Lightbox galeri
    const lb = document.getElementById('lightbox');
    const items = Array.from(document.querySelectorAll('[data-lightbox]'));
    if (lb && items.length) {
        const img = lb.querySelector('img');
        const cap = lb.querySelector('.lb-cap');
        let idx = 0;
        // ganti foto: fade-out → muat & dekode foto baru → fade-in (tanpa lompatan); saat pertama dibuka langsung diset
        const show = (i, instant) => {
            idx = (i + items.length) % items.length;
            const src = items[idx].dataset.lightbox;
            cap.textContent = `${items[idx].dataset.caption || ''} (${idx + 1}/${items.length})`;
            if (instant) { img.src = src; img.classList.remove('is-swap'); return; }
            const token = ++swapToken;
            img.classList.add('is-swap');
            const pre = new Image();
            const done = () => { if (token !== swapToken) return; img.src = src; requestAnimationFrame(() => img.classList.remove('is-swap')); };
            pre.onload = pre.onerror = () => setTimeout(done, 120);
            pre.src = src;
        };
        let swapToken = 0;
        const open = (i) => { show(i, true); lb.classList.add('open'); document.body.style.overflow = 'hidden'; };
        const close = () => { lb.classList.remove('open'); document.body.style.overflow = ''; };
        items.forEach((el, i) => el.addEventListener('click', () => open(i)));
        lb.querySelector('.lb-close').addEventListener('click', close);
        lb.querySelector('.lb-prev').addEventListener('click', () => show(idx - 1));
        lb.querySelector('.lb-next').addEventListener('click', () => show(idx + 1));
        lb.addEventListener('click', (e) => { if (e.target === lb) close(); });
        document.addEventListener('keydown', (e) => {
            if (!lb.classList.contains('open')) return;
            if (e.key === 'Escape') close();
            if (e.key === 'ArrowLeft') show(idx - 1);
            if (e.key === 'ArrowRight') show(idx + 1);
        });
    }

    // Scroll-spy tab detail
    const tabs = document.querySelectorAll('.section-tabs a');
    if (tabs.length && 'IntersectionObserver' in window) {
        const map = new Map();
        tabs.forEach((a) => { const s = document.querySelector(a.getAttribute('href')); if (s) map.set(s, a); });
        const io = new IntersectionObserver((entries) => {
            entries.forEach((en) => {
                if (en.isIntersecting) {
                    tabs.forEach((t) => t.classList.remove('active'));
                    map.get(en.target)?.classList.add('active');
                }
            });
        }, { rootMargin: '-30% 0px -60% 0px' });
        map.forEach((_, s) => io.observe(s));
    }

    // Klik tab -> smooth scroll ke bagian terkait. Posisi judul dijaga CSS (.d-section { scroll-margin-top: tinggi navbar + jarak }),
    // jadi tidak tertutup navbar. Hormati preferensi "kurangi gerakan"; hash URL ikut diperbarui; fokus dipindah untuk pembaca layar.
    const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
    tabs.forEach((a) => a.addEventListener('click', (e) => {
        const id = (a.getAttribute('href') || '').slice(1);
        const target = id ? document.getElementById(id) : null;
        if (!target) return;
        e.preventDefault();
        target.scrollIntoView({ behavior: reduceMotion.matches ? 'auto' : 'smooth', block: 'start' });
        if (history.pushState) history.pushState(null, '', '#' + id);
        tabs.forEach((t) => t.classList.toggle('active', t === a));
        target.setAttribute('tabindex', '-1');
        target.focus({ preventScroll: true });
    }));

    // Jadwal -> tautan WhatsApp
    const wa = document.querySelector('[data-wa-base]');
    if (wa) {
        const people = document.getElementById('bk-people');
        const refresh = () => {
            const sel = document.querySelector('input[name="schedule"]:checked');
            let text = wa.dataset.waBase;
            if (sel) text += ` Jadwal: ${sel.dataset.label}.`;
            if (people) text += ` Jumlah peserta: ${people.value} orang.`;
            const url = `https://wa.me/${wa.dataset.waNumber}?text=${encodeURIComponent(text)}`;
            document.querySelectorAll('[data-wa-link]').forEach((a) => { a.href = url; });
            const bk = wa.dataset.bookBase;
            if (bk) document.querySelectorAll('[data-book-link]').forEach((a) => { const q = new URLSearchParams(); if (sel) q.set('schedule', sel.value); if (people) q.set('people', people.value); a.href = q.toString() ? `${bk}?${q}` : bk; });
        };
        document.querySelectorAll('input[name="schedule"], #bk-people').forEach((el) => el.addEventListener('change', refresh));
        refresh();
    }

    // Slider harga sinkron dengan input
    document.querySelectorAll('[data-range-for]').forEach((r) => {
        const input = document.getElementById(r.dataset.rangeFor);
        if (!input) return;
        r.addEventListener('input', () => { input.value = r.value; });
        input.addEventListener('input', () => { if (input.value !== '') r.value = input.value; });
    });

});

// Filter provinsi halaman Destinasi (multi-pilih): dropdown + pencarian (≥768px) / bottom sheet (≤767px).
// Data dari server: kartu destinasi ber-atribut data-province; daftar provinsi + jumlahnya dari database.
document.addEventListener('DOMContentLoaded', () => {
    const root = document.querySelector('[data-dest-filter]');
    if (!root) return;
    const items = [...document.querySelectorAll('[data-province]')];
    const total = items.length;
    const trigger = root.querySelector('[data-prov-trigger]');
    const panel = root.querySelector('[data-prov-panel]');
    const backdrop = root.querySelector('[data-prov-backdrop]');
    const search = root.querySelector('[data-prov-search]');
    const rows = [...root.querySelectorAll('.prov-opt')];
    const allBox = root.querySelector('input[data-all]');
    const boxes = [...root.querySelectorAll('input[name="prov"]')];
    const none = root.querySelector('[data-prov-none]');
    const allBtn = root.querySelector('[data-dest-all]');
    const label = root.querySelector('[data-prov-label]');
    const badge = root.querySelector('[data-prov-badge]');
    const result = root.querySelector('[data-dest-result]');
    const active = root.querySelector('[data-dest-active]');
    const chips = root.querySelector('[data-dest-chips]');
    const empty = document.getElementById('destEmpty');
    const queryProvince = document.querySelector('[data-dest-query-prov]');
    const popover = window.matchMedia('(min-width: 768px)');
    let applied = [];

    const checked = () => boxes.filter((b) => b.checked).map((b) => b.value);
    const isOpen = () => panel.classList.contains('open');
    const esc = (s) => s.replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

    // "Semua provinsi" = tidak ada provinsi yang dipilih
    function syncAll() { allBox.checked = checked().length === 0; }
    function setChecked(values) { boxes.forEach((b) => { b.checked = values.includes(b.value); }); syncAll(); }

    function open() {
        setChecked(applied);
        panel.classList.add('open'); backdrop.classList.add('open');
        trigger.setAttribute('aria-expanded', 'true');
        if (!popover.matches) {
            document.body.classList.add('prov-lock');
        } else {
            // pastikan popover (termasuk Reset/Terapkan) muat di layar: gulir halaman bila ruang di bawah tombol kurang
            const rect = trigger.getBoundingClientRect();
            const need = rect.height + 8 + 62 + 62 + 12 + Math.min(320, Math.max(140, window.innerHeight - 360));
            if (rect.top + need > window.innerHeight - 12) window.scrollTo({ top: window.scrollY + rect.top - 112, behavior: 'smooth' });
        }
        // autofokus dengan percobaan ulang (panel baru tampil setelah transisi singkat)
        const target = popover.matches ? search : panel.querySelector('.prov-close');
        let tries = 0;
        const tryFocus = () => { try { target.focus({ preventScroll: true }); } catch (e) {} if (document.activeElement !== target && tries++ < 8 && isOpen()) setTimeout(tryFocus, 60); };
        setTimeout(tryFocus, 40);
    }
    function close(returnFocus) {
        panel.classList.remove('open'); backdrop.classList.remove('open');
        trigger.setAttribute('aria-expanded', 'false');
        document.body.classList.remove('prov-lock');
        if (returnFocus) trigger.focus({ preventScroll: true });
    }

    function apply(values) {
        applied = values.slice();
        const set = new Set(applied);
        let shown = 0;
        items.forEach((it) => { const ok = set.size === 0 || set.has(it.dataset.province); it.classList.toggle('d-none', !ok); if (ok) shown++; });
        if (empty) empty.classList.toggle('d-none', shown > 0);
        const n = applied.length;
        const on = n > 0;
        trigger.classList.toggle('is-active', on);
        label.textContent = !on ? T('pickProvince', 'Pilih Provinsi') : (n === 1 ? applied[0] : T('nProvinces', ':n provinsi', { n }));
        badge.textContent = on ? String(n) : '';
        allBtn.classList.toggle('btn-primary', !on);
        allBtn.classList.toggle('btn-outline-primary', on);
        allBtn.setAttribute('aria-pressed', on ? 'false' : 'true');
        result.innerHTML = on ? T('showingSome', 'Menampilkan <b>:shown</b> dari :total destinasi', { shown, total }) : T('showingAll', 'Menampilkan semua <b>:total</b> destinasi', { total });
        active.hidden = !on;
        chips.innerHTML = applied.map((p) => '<span class="chip">' + esc(p) + '<a href="#" role="button" data-chip-remove="' + esc(p) + '" aria-label="' + esc(T('removeFilter', 'Hapus filter :label', { label: p })) + '"><i class="fa-solid fa-xmark"></i></a></span>').join('');
        setChecked(applied);
        try {
            const u = new URL(location.href);
            if (on) u.searchParams.set('provinsi', applied.join(',')); else u.searchParams.delete('provinsi');
            history.replaceState(null, '', u);
        } catch (e) {}
        if (queryProvince) queryProvince.value = applied.join(',');
    }
    function filterRows() {
        const q = search.value.trim().toLowerCase();
        let visible = 0;
        rows.forEach((r) => {
            const hit = r.hasAttribute('data-opt-all') ? q === '' : (r.dataset.optName || '').includes(q);
            r.classList.toggle('is-hidden', !hit);
            if (hit) visible++;
        });
        none.hidden = visible > 0;
    }
    function reset() { search.value = ''; filterRows(); apply([]); }

    // interaksi
    trigger.addEventListener('click', () => (isOpen() ? close(false) : open()));
    root.querySelector('[data-prov-close]').addEventListener('click', () => close(true));
    backdrop.addEventListener('click', () => close(true));
    root.querySelector('[data-prov-apply]').addEventListener('click', () => { apply(checked()); close(true); });
    root.querySelector('[data-prov-reset]').addEventListener('click', () => { reset(); close(true); });
    allBtn.addEventListener('click', reset);
    allBox.addEventListener('change', () => { if (allBox.checked) setChecked([]); else allBox.checked = true; });
    boxes.forEach((b) => b.addEventListener('change', syncAll));
    search.addEventListener('input', filterRows);
    search.addEventListener('keydown', (e) => {
        if (e.key !== 'Enter') return;
        e.preventDefault();
        const first = rows.find((r) => !r.classList.contains('is-hidden') && !r.hasAttribute('data-opt-all'));
        if (first) { const b = first.querySelector('input'); b.checked = !b.checked; syncAll(); }
    });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && isOpen()) close(true); });
    document.addEventListener('click', (e) => { if (popover.matches && isOpen() && !panel.contains(e.target) && !trigger.contains(e.target)) close(false); });
    popover.addEventListener('change', () => close(false));
    // hapus satu chip / atur ulang (juga dari pesan "tidak ditemukan")
    document.addEventListener('click', (e) => {
        const rm = e.target.closest('[data-chip-remove]');
        if (rm) { e.preventDefault(); apply(applied.filter((p) => p !== rm.dataset.chipRemove)); return; }
        const clr = e.target.closest('[data-dest-clear]');
        if (clr) { e.preventDefault(); reset(); }
    });

    // Tautan langsung: ?provinsi=Bali,Jawa+Timur
    const want = (new URLSearchParams(location.search).get('provinsi') || '').split(',').map((s) => s.trim()).filter((s) => boxes.some((b) => b.value === s));
    if (want.length) apply(want);
});

// Sticky sadar-tinggi (sidebar booking, ringkasan booking/checkout).
// Ukuran panel TIDAK dikecilkan. Bila panel lebih tinggi dari area layar, `top` dibuat negatif sehingga dasar panel
// menempel di tepi bawah layar; bagian atas ikut tergulung mengikuti scroll halaman. Tidak ada scrollbar internal.
(function () {
    const panels = [...document.querySelectorAll('.sticky-side:not(.sticky-side--scroll)')];
    if (!panels.length) return;
    const desktop = window.matchMedia('(min-width: 992px)');
    const GAP = 16;
    const fit = () => {
        panels.forEach((el) => {
            if (!desktop.matches) { el.style.removeProperty('--sticky-top'); return; }
            const nav = document.querySelector('.ut-nav');
            const base = (nav ? nav.offsetHeight : 96) + 12; // tab detail tidak sticky, jadi tidak ikut dihitung
            const top = Math.min(base, window.innerHeight - el.offsetHeight - GAP);
            el.style.setProperty('--sticky-top', Math.round(top) + 'px');
        });
    };
    fit();
    window.addEventListener('resize', fit);
    window.addEventListener('load', fit);
    if (desktop.addEventListener) desktop.addEventListener('change', fit);
    if ('ResizeObserver' in window) { const ro = new ResizeObserver(fit); panels.forEach((p) => ro.observe(p)); }
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(fit);
})();

// ===== Hero slider homepage =====
// Crossfade + zoom halus (hanya opacity/transform). Foto berikutnya DIDEKODE dulu sebelum tampil (tanpa kedipan/layar kosong);
// foto lama tetap penuh di bawah foto baru sampai fade selesai. Teks keluar saat crossfade dimulai, diganti di tengah transisi,
// lalu masuk bertahap. Autoplay: bilah progres di thumbnail aktif = timer (animationend) sehingga otomatis berhenti saat dijeda.
document.addEventListener('DOMContentLoaded', () => {
    const root = document.querySelector('[data-hero]');
    if (!root) return;
    const slides = [...root.querySelectorAll('[data-hero-slide]')];
    const thumbs = [...root.querySelectorAll('[data-hero-thumb]')];
    const track = root.querySelector('[data-hero-track]');
    const copy = root.querySelector('[data-hero-copy]');
    const title = root.querySelector('[data-hero-title]');
    const loc = root.querySelector('[data-hero-loc] span');
    const desc = root.querySelector('[data-hero-desc]');
    const link = root.querySelector('[data-hero-link]');
    const price = root.querySelector('[data-hero-price]');
    let data = [];
    try { data = JSON.parse(root.dataset.slides || '[]'); } catch (e) { data = []; }
    const n = Math.min(slides.length, data.length);
    if (n < 2) return;

    const reduceMq = window.matchMedia('(prefers-reduced-motion: reduce)');
    const FADE = 1100;       // harus sama dengan $hs-fade di SCSS
    const TEXT_SWAP = 380;   // teks diganti setelah keluar (sinkron dengan awal crossfade)
    root.style.setProperty('--hs-interval', (parseInt(root.dataset.interval, 10) || 6500) + 'ms');

    let current = 0;
    let busy = false;
    let queued = null;
    let userPaused = reduceMq.matches;   // reduced motion: tidak autoplay
    let hoverPaused = false;
    const loaded = new Set([0]);

    // ---- pemuatan & dekode foto ----
    function loadSlide(i) {
        const img = slides[i].querySelector('img');
        if (!img) return Promise.resolve();
        if (!img.getAttribute('src') && img.dataset.src) img.src = img.dataset.src;
        loaded.add(i);
        const ready = img.decode ? img.decode().catch(() => {}) : new Promise((res) => { img.complete ? res() : (img.onload = img.onerror = res); });
        // jangan menunggu lebih dari 2,5 dtk (koneksi lambat): tetap lanjut agar UI tidak macet
        return Promise.race([ready, new Promise((res) => setTimeout(res, 2500))]);
    }
    // muat slide lain setelah halaman selesai (tidak membebani render awal)
    const preloadRest = () => { for (let i = 1; i < n; i++) setTimeout(() => loadSlide(i), 300 * i); };
    if (document.readyState === 'complete') setTimeout(preloadRest, 600); else window.addEventListener('load', () => setTimeout(preloadRest, 600));

    // ---- status autoplay (kelas pada root mengendalikan progres CSS) ----
    function syncPlayState() {
        const playing = !userPaused && !reduceMq.matches;
        root.classList.toggle('is-playing', playing);
        root.classList.toggle('is-paused', playing && (hoverPaused || document.hidden));
        const toggle = root.querySelector('[data-hero-toggle]');
        if (toggle) {
            toggle.hidden = reduceMq.matches;   // reduced-motion: tidak ada autoplay, jadi tombol tidak relevan
            toggle.setAttribute('aria-pressed', userPaused ? 'true' : 'false');
            toggle.setAttribute('aria-label', userPaused ? T('play', 'Putar pergantian otomatis') : T('pause', 'Jeda pergantian otomatis'));
            toggle.firstElementChild.className = userPaused ? 'fa-solid fa-play' : 'fa-solid fa-pause';
        }
        copy.setAttribute('aria-live', playing ? 'off' : 'polite');
    }
    function restartProgress() {
        // mulai ulang animasi progres thumbnail aktif
        const bar = thumbs[current].querySelector('.hs-prog i');
        if (!bar) return;
        bar.style.animation = 'none';
        void bar.offsetWidth;
        bar.style.animation = '';
    }

    // ---- ganti slide ----
    async function go(to, manual) {
        to = ((to % n) + n) % n;
        if (manual) queued = null;
        if (to === current) { restartProgress(); return; }
        // Benturan: autoplay TIDAK PERNAH mengantre (ia hanya mengulang hitungan); hanya klik manual yang diantre,
        // dan klik manual terakhir selalu menang atas autoplay maupun klik sebelumnya.
        if (busy) { if (manual) queued = to; else restartProgress(); return; }
        busy = true; syncPlayState();

        await loadSlide(to);                  // foto siap dulu → tidak ada kedipan

        const from = current;
        const prev = slides[from], next = slides[to];
        // 1) foto: lama tetap penuh di bawah, baru fade-in di atas
        prev.classList.remove('is-active'); prev.classList.add('is-leaving');
        next.classList.remove('is-leaving'); next.classList.add('is-active');
        // 2) thumbnail & indikator langsung berpindah
        thumbs[from].classList.remove('is-active'); thumbs[from].removeAttribute('aria-current');
        thumbs[to].classList.add('is-active'); thumbs[to].setAttribute('aria-current', 'true');
        current = to;
        if (track.scrollWidth > track.clientWidth + 4) {
            const t = thumbs[to];
            track.scrollTo({ left: t.offsetLeft - (track.clientWidth - t.offsetWidth) / 2, behavior: reduceMq.matches ? 'auto' : 'smooth' });
        }
        restartProgress();

        // 3) teks: keluar bersamaan dengan awal crossfade, diganti di tengah, lalu masuk bertahap
        const d = data[to];
        const swap = () => {
            title.textContent = d.label; loc.textContent = d.location; desc.textContent = d.desc;
            link.href = d.url; if (price) price.textContent = T('startFrom', 'Mulai :price', { price: d.price });
            copy.classList.remove('is-out'); copy.classList.add('is-in');
        };
        if (reduceMq.matches) { swap(); }
        else {
            copy.classList.remove('is-in'); copy.classList.add('is-out');
            await new Promise((r) => setTimeout(r, TEXT_SWAP));
            swap();
        }

        // 4) selesai: lepaskan slide lama setelah fade baru penuh
        await new Promise((r) => setTimeout(r, reduceMq.matches ? 0 : Math.max(0, FADE - TEXT_SWAP) + 60));
        prev.classList.remove('is-leaving');
        copy.classList.remove('is-in');
        busy = false; syncPlayState();
        if (queued !== null) { const q = queued; queued = null; go(q, true); }
    }

    // ---- interaksi ----
    thumbs.forEach((t, i) => t.addEventListener('click', () => { go(i, true); }));
    track.addEventListener('keydown', (e) => {
        if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
        e.preventDefault();
        const to = (current + (e.key === 'ArrowRight' ? 1 : -1) + n) % n;
        go(to, true); thumbs[to].focus({ preventScroll: true });
    });
    const toggle = root.querySelector('[data-hero-toggle]');
    if (toggle) toggle.addEventListener('click', () => { userPaused = !userPaused; syncPlayState(); if (!userPaused) restartProgress(); });

    // jeda sementara saat pengguna berinteraksi (hover/fokus/sentuh)
    const pause = () => { hoverPaused = true; syncPlayState(); };
    const resume = () => { hoverPaused = false; syncPlayState(); };
    root.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') pause(); });
    root.addEventListener('pointerleave', (e) => { if (e.pointerType === 'mouse') resume(); });
    root.addEventListener('focusin', pause);
    root.addEventListener('focusout', (e) => { if (!root.contains(e.relatedTarget)) resume(); });
    root.addEventListener('touchstart', pause, { passive: true });
    root.addEventListener('touchend', () => setTimeout(resume, 4000), { passive: true });
    document.addEventListener('visibilitychange', syncPlayState);

    // geser horizontal pada foto/teks (mobile) = ganti destinasi
    let sx = 0, sy = 0;
    root.querySelector('.hs-inner').addEventListener('touchstart', (e) => { sx = e.touches[0].clientX; sy = e.touches[0].clientY; }, { passive: true });
    root.querySelector('.hs-inner').addEventListener('touchend', (e) => {
        if (e.target.closest('[data-hero-track]')) return;   // carousel thumbnail menggulir sendiri
        const dx = e.changedTouches[0].clientX - sx, dy = e.changedTouches[0].clientY - sy;
        if (Math.abs(dx) > 55 && Math.abs(dx) > Math.abs(dy) * 1.4) go(current + (dx < 0 ? 1 : -1), true);
    }, { passive: true });

    // timer autoplay: progres thumbnail aktif selesai → destinasi berikutnya
    root.addEventListener('animationend', (e) => {
        if (e.animationName === 'hsProg' && !userPaused && !reduceMq.matches) go(current + 1, false);
    });

    const onReduce = () => { userPaused = reduceMq.matches ? true : userPaused; syncPlayState(); };
    if (reduceMq.addEventListener) reduceMq.addEventListener('change', onReduce);

    root.classList.add('is-ready');
    syncPlayState();
});

// Navbar beranda: transparan di atas hero → putih halus saat tergulir (histeresis 16px/4px agar tidak berkedip di batas).
(function () {
    const nav = document.querySelector('[data-nav].ut-nav--overlay');
    if (!nav) return;
    const ON = 16, OFF = 4;
    let ticking = false;
    const update = () => {
        ticking = false;
        const y = window.scrollY;
        if (y > ON) nav.classList.add('is-scrolled');
        else if (y <= OFF) nav.classList.remove('is-scrolled');
    };
    update();
    window.addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
    // menu mobile terbuka di atas hero: panel putih → bar juga putih agar menyatu & terbaca
    const menu = document.getElementById('mainNav');
    if (menu) {
        menu.addEventListener('show.bs.collapse', () => nav.classList.add('is-open'));
        menu.addEventListener('hidden.bs.collapse', () => nav.classList.remove('is-open'));
    }
})();

// Fade-up ringan saat elemen pertama kali masuk viewport — hanya halaman marketing (body[data-reveal]),
// hanya elemen di bawah lipatan layar, sekali saja (tidak berulang saat scroll naik-turun), tanpa layout shift.
(function () {
    if (!document.body.hasAttribute('data-reveal')) return;
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)) return;
    const SEL = '.section-heading, .mosaic .dest-card, .ut-card, .ut-card--why, .ut-panel, .why-card';
    const SKIP = '.hero-slider, .hs-search-wrap, .page-banner, .ut-footer, .dest-toolbar, .prov-panel, .sticky-side, .filter-box, [data-no-reveal]';
    const vh = window.innerHeight;
    const els = [...document.querySelectorAll('main ' + SEL.split(',').map((s) => s.trim()).join(', main '))].filter((e) => !e.closest(SKIP));
    const io = new IntersectionObserver((entries) => {
        entries.forEach((en) => {
            if (!en.isIntersecting) return;
            const el = en.target;
            io.unobserve(el);
            el.classList.add('is-in');
            // setelah selesai: lepas kelas agar transisi hover asli (angkat card) kembali normal
            const off = (ev) => { if (ev.propertyName !== 'transform') return; el.classList.remove('reveal', 'is-in'); el.style.removeProperty('--rv'); el.removeEventListener('transitionend', off); };
            el.addEventListener('transitionend', off);
        });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
    els.forEach((el) => {
        if (el.getBoundingClientRect().top < vh * 0.92) return;       // sudah terlihat saat halaman dibuka: tidak dianimasikan
        const wrap = el.closest('[class*="col-"]') || el;
        const sibs = [...(wrap.parentElement ? wrap.parentElement.children : [wrap])];
        el.style.setProperty('--rv', String(Math.min(Math.max(sibs.indexOf(wrap), 0), 4)));
        el.classList.add('reveal');
        io.observe(el);
    });
})();

// Tombol WhatsApp melayang jangan menutupi thumbnail slider Beranda di layar kecil: disembunyikan selama thumbnail terlihat.
(function () {
    const wa = document.querySelector('.wa-float');
    const thumbs = document.querySelector('.hs-thumbs');
    if (!wa || !thumbs || !('IntersectionObserver' in window)) return;
    const small = window.matchMedia('(max-width: 767.98px)');
    let seen = false;
    const apply = () => wa.classList.toggle('wa-float--away', small.matches && seen);
    new IntersectionObserver((es) => { seen = es[0].isIntersecting; apply(); }, { threshold: 0.05 }).observe(thumbs);
    small.addEventListener ? small.addEventListener('change', apply) : small.addListener(apply);
})();

// Halaman artikel: bilah progres baca dan tombol salin tautan.
(() => {
    const bar = document.querySelector('[data-read-progress]');
    const body = document.querySelector('[data-article-body]');
    if (bar && body) {
        let ticking = false;
        const update = () => {
            const r = body.getBoundingClientRect();
            const total = r.height - window.innerHeight * 0.6;
            const done = Math.min(1, Math.max(0, (-r.top + window.innerHeight * 0.2) / Math.max(total, 1)));
            bar.style.transform = 'scaleX(' + done.toFixed(3) + ')';
            ticking = false;
        };
        window.addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
        window.addEventListener('resize', update);
        update();
    }
    document.querySelectorAll('[data-copy-link]').forEach((btn) => {
        btn.addEventListener('click', async () => {
            const url = btn.getAttribute('data-copy-link');
            const label = btn.querySelector('[data-copy-label]');
            const done = () => { if (label) { const old = label.textContent; label.textContent = T('copied', 'Tersalin!'); setTimeout(() => { label.textContent = old; }, 1800); } btn.classList.add('is-done'); setTimeout(() => btn.classList.remove('is-done'), 1800); };
            try { await navigator.clipboard.writeText(url); done(); } catch (e) {
                const t = document.createElement('textarea'); t.value = url; t.style.position = 'fixed'; t.style.opacity = '0'; document.body.appendChild(t); t.select();
                try { document.execCommand('copy'); done(); } catch (_) { window.prompt('Salin tautan ini:', url); }
                t.remove();
            }
        });
    });
})();

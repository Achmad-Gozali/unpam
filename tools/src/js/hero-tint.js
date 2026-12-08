// Overlay hero yang menyesuaikan foto: tiap slide punya lapisan .hs-tint sendiri (ikut crossfade slider),
// warnanya diambil dari warna dominan sisi teks foto dan opasitasnya disetel agar teks putih tetap terbaca.
// Tidak mengubah logika slider; bila foto tidak bisa dibaca (mis. lintas-origin) tint netral bawaan CSS dipakai.
(function () {
    const lum = (r, g, b) => {
        const f = (c) => { c /= 255; return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); };
        return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b);
    };
    const hsl2rgb = (h, s, l) => {
        const a = s * Math.min(l, 1 - l);
        const f = (n) => { const k = (n + h / 30) % 12; return l - a * Math.max(-1, Math.min(k - 3, 9 - k, 1)); };
        return [Math.round(f(0) * 255), Math.round(f(8) * 255), Math.round(f(4) * 255)];
    };

    function analyse(img) {
        const W = 48, H = 30;
        const canvas = document.createElement('canvas');
        canvas.width = W; canvas.height = H;
        const ctx = canvas.getContext('2d', { willReadFrequently: true });
        ctx.drawImage(img, 0, 0, W, H);
        const cols = Math.floor(W * 0.6);              // sisi kiri = area teks
        const px = ctx.getImageData(0, 0, cols, H).data;
        let sx = 0, sy = 0, wsum = 0, ssum = 0, n = 0;
        const lums = [];
        for (let i = 0; i < px.length; i += 4) {
            const r = px[i], g = px[i + 1], b = px[i + 2];
            const mx = Math.max(r, g, b), mn = Math.min(r, g, b);
            const v = mx / 255, s = mx === 0 ? 0 : (mx - mn) / mx;
            lums.push(lum(r, g, b));
            ssum += s; n++;
            if (mx === mn || v < 0.25) continue;
            let h;
            const d = mx - mn;
            if (mx === r) h = ((g - b) / d) % 6; else if (mx === g) h = (b - r) / d + 2; else h = (r - g) / d + 4;
            h *= 60;
            const w = s * v * v * v;                    // area terang & jenuh (langit, air, bukit tersinari) menentukan suasana
            sx += Math.cos(h * Math.PI / 180) * w; sy += Math.sin(h * Math.PI / 180) * w; wsum += w;
        }
        lums.sort((a, b) => a - b);
        const p85 = lums[Math.floor(lums.length * 0.85)] || 0.3;
        let hue = wsum > 0.5 ? (Math.atan2(sy, sx) * 180 / Math.PI + 360) % 360 : 215;
        const sat = Math.max(0.24, Math.min(0.55, (ssum / n) * 0.9));
        const rgb = hsl2rgb(hue, sat, 0.16);
        const tl = lum(rgb[0], rgb[1], rgb[2]);
        // opasitas minimum agar bagian foto yang cerah di belakang teks tetap berkontras ≥ ~4:1 dengan teks putih
        let a = p85 > 0.2 ? (p85 - 0.2) / (p85 - tl) : 0.5;
        a = Math.max(0.5, Math.min(0.8, a));
        return { rgb, a };
    }

    function apply(slide) {
        const img = slide.querySelector('img');
        const tint = slide.querySelector('.hs-tint');
        if (!img || !tint) return;
        const run = () => {
            try {
                const { rgb, a } = analyse(img);
                tint.style.setProperty('--tint', rgb.join(','));
                tint.style.setProperty('--tint-a', a.toFixed(2));
                tint.dataset.tint = rgb.join(',') + ' / ' + a.toFixed(2);
            } catch (e) { /* canvas tercemar: pakai tint netral */ }
        };
        // slide aktif dianalisis langsung; slide lain ditunda (±5 dtk, atau saat slide jadi aktif) agar decode gambar besar tidak memblokir main thread saat load
        let done = false;
        const once = () => { if (!done) { done = true; run(); } };
        const go = () => {
            if (slide.classList.contains('is-active')) return once();
            const t = setTimeout(once, 5000);
            new MutationObserver((m, o) => { if (slide.classList.contains('is-active')) { clearTimeout(t); o.disconnect(); once(); } })
                .observe(slide, { attributes: true, attributeFilter: ['class'] });
        };
        if (img.complete && img.naturalWidth) go(); else img.addEventListener('load', go, { once: true });
    }

    document.addEventListener('DOMContentLoaded', () => {
        document.querySelectorAll('.hero-slider .hs-slide').forEach(apply);
    });
})();

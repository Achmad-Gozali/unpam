"""Hasilkan vercel.json dari tools/routes.py (sumber tunggal URL).
 - redirects 301: SEMUA URL lama (*.html struktur datar) dan akses langsung ke berkas (/pages/about.html) -> URL bersih.
   Query string (?code=..., ?q=..., ?email=...) diteruskan otomatis oleh Vercel pada redirect.
 - rewrites: URL bersih -> berkas HTML (mis. /about -> /pages/about.html)
 - headers: cache HTML selalu revalidate; aset ber-hash immutable; gambar/font cache panjang
Jalankan: python tools/vercel_config.py  (otomatis di build_all.py)"""
import io, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routes

REVALIDATE = {'key': 'Cache-Control', 'value': 'public, max-age=0, must-revalidate'}
IMMUTABLE = {'key': 'Cache-Control', 'value': 'public, max-age=31536000, immutable'}
MEDIA = {'key': 'Cache-Control', 'value': 'public, max-age=86400, stale-while-revalidate=604800'}


def build():
    rs = routes.routes()
    redirects, seen = [], set()

    def add(src, dst):
        if src in seen or src == dst: return
        seen.add(src); redirects.append({'source': src, 'destination': dst, 'statusCode': 301})

    for r in rs:
        if not r['url']: continue
        add('/' + r['old'], r['url'])                  # URL lama (struktur datar)
        if r['file'] != r['old']: add('/' + r['file'], r['url'])   # akses langsung ke berkas -> URL bersih
    for old, url in routes.LEGACY_REDIRECTS.items(): add('/' + old, url)
    for src, dst in routes.EXTRA_REDIRECTS.items(): add(src, dst)
    rewrites = [{'source': r['url'], 'destination': '/' + r['file']} for r in rs if r['url'] and r['url'] != '/']
    return {
        'trailingSlash': False,
        'redirects': redirects,
        'rewrites': rewrites,
        'headers': [
            {'source': '/((?!assets/).*)', 'headers': [REVALIDATE]},
            {'source': '/assets/css/site.:hash([0-9a-f]{8}).css', 'headers': [IMMUTABLE]},
            {'source': '/assets/js/site.:hash([0-9a-f]{8}).js', 'headers': [IMMUTABLE]},
            {'source': '/assets/js/i18n-en.:hash([0-9a-f]{8}).js', 'headers': [IMMUTABLE]},
            {'source': '/assets/images/:path*', 'headers': [MEDIA]},
            {'source': '/assets/fonts/:path*', 'headers': [MEDIA]},
        ],
    }


def main():
    cfg = build()
    io.open(os.path.join(routes.ROOT, 'vercel.json'), 'w', encoding='utf8', newline='\n').write(json.dumps(cfg, indent=2, ensure_ascii=False) + '\n')
    print('vercel.json:', len(cfg['redirects']), 'redirect 301,', len(cfg['rewrites']), 'rewrite')


if __name__ == '__main__':
    main()

"""Sumber tunggal struktur berkas dan URL website UNPAM TRIP.

Dipakai oleh: build_site.py (generator), optimize_html.py, search_index.py, vercel_config.py, sitemap.py,
migrate_structure.py (migrasi satu kali) dan dev_server.py.

Konsep:
  file  = lokasi berkas HTML di repo (posix, relatif root), mis. 'trips/bromo-sunrise-escape.html'
  url   = alamat publik yang bersih (tanpa .html), mis. '/trips/bromo-sunrise-escape'
  old   = nama berkas lama (struktur datar sebelum restrukturisasi), mis. 'trip-bromo-sunrise-escape-2h1m.html'
"""
import json, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SKIP_DIRS = {'assets', 'tools', 'docs', 'node_modules', '.git', '.vercel', '.claude'}

# halaman tetap: old -> (file baru, url)
STATIC = {
    'index.html': ('index.html', '/'),
    'open-trip.html': ('open-trip.html', '/open-trip'),
    'checkout.html': ('checkout.html', '/checkout'),
    'invoice.html': ('invoice.html', '/invoice'),
    '404.html': ('404.html', None),
    'tentang-kami.html': ('pages/about.html', '/about'),
    'kontak-kami.html': ('pages/contact.html', '/contact'),
    'private-trip.html': ('pages/private-trip.html', '/private-trip'),
    'wisata-indonesia.html': ('pages/explore-indonesia.html', '/explore-indonesia'),
    'kebijakan-privasi.html': ('pages/privacy-policy.html', '/privacy-policy'),
    'syarat-ketentuan.html': ('pages/terms.html', '/terms'),
    'kebijakan-pengembalian-dana.html': ('pages/refund-policy.html', '/refund-policy'),
    'destinasi.html': ('destinations/index.html', '/destinations'),
    'artikel.html': ('articles/index.html', '/articles'),
}
# halaman pengalihan lama (stub meta-refresh) -> kini redirect 301 di vercel.json, berkasnya dihapus
LEGACY_REDIRECTS = {
    'paket.html': '/open-trip', 'detail.html': '/open-trip', 'pesan.html': '/open-trip',
    'tentang.html': '/about', 'kontak.html': '/contact',
}
# URL tanpa halaman daftar sendiri -> arahkan ke halaman daftar yang ada
EXTRA_REDIRECTS = {'/trips': '/open-trip', '/bookings': '/open-trip'}


def clean_trip_slug(slug):
    """'bromo-sunrise-escape-2h1m' -> 'bromo-sunrise-escape' (durasi tetap tampil di dalam halaman)."""
    return re.sub(r'-\d+h\d+m$', '', slug)


def _data():
    return json.load(open(os.path.join(ROOT, 'tools', 'data.json'), encoding='utf8'))


def routes():
    """Daftar semua rute: list of dict(old, file, url, kind)."""
    d = _data()
    out = [dict(old=o, file=f, url=u, kind='page') for o, (f, u) in STATIC.items()]
    for t in d['trips']:
        s, c = t['slug'], clean_trip_slug(t['slug'])
        out.append(dict(old=f'trip-{s}.html', file=f'trips/{c}.html', url=f'/trips/{c}', kind='trip', slug=s))
        out.append(dict(old=f'booking-{s}.html', file=f'bookings/{c}.html', url=f'/bookings/{c}', kind='booking', slug=s))
    for x in d['destinations']:
        s = x['slug']
        out.append(dict(old=f'destinasi-{s}.html', file=f'destinations/{s}.html', url=f'/destinations/{s}', kind='destination', slug=s))
    for a in d['articles']:
        s = a['slug']
        out.append(dict(old=f'artikel-{s}.html', file=f'articles/{s}.html', url=f'/articles/{s}', kind='article', slug=s))
    urls = [r['url'] for r in out if r['url']]
    assert len(urls) == len(set(urls)), 'URL ganda'
    return out


def old_to_url():
    return {r['old']: r['url'] for r in routes() if r['url']}


def trip_url(slug): return '/trips/' + clean_trip_slug(slug)
def booking_url(slug): return '/bookings/' + clean_trip_slug(slug)
def destination_url(slug): return '/destinations/' + slug
def article_url(slug): return '/articles/' + slug


def html_files():
    """Semua berkas HTML situs (posix, relatif root), tanpa folder aset/alat/dokumentasi."""
    res = []
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in files:
            if f.endswith('.html'):
                res.append(os.path.relpath(os.path.join(base, f), ROOT).replace(os.sep, '/'))
    return sorted(res)


def url_for_file(rel):
    for r in routes():
        if r['file'] == rel: return r['url']
    return None


def file_for_url(url):
    for r in routes():
        if r['url'] == url: return r['file']
    return None

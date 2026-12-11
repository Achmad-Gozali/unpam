"""Buat sitemap.xml + robots.txt dari tools/routes.py. Butuh alamat situs (domain produksi):
   SITE_URL=https://domain-anda.com python tools/sitemap.py     atau   python tools/sitemap.py https://domain-anda.com
Tanpa alamat, langkah ini dilewati (sitemap wajib memakai URL absolut; tidak ada domain yang ditebak)."""
import io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routes

SKIP = {'/checkout', '/invoice'}   # halaman transaksional (isi dari localStorage), tidak untuk diindeks
SKIP_PREFIX = ('/bookings/',)


def main(base=None):
    base = (base or (sys.argv[1] if len(sys.argv) > 1 else '') or os.environ.get('SITE_URL', '')).rstrip('/')
    if not base:
        print('sitemap: dilewati (set SITE_URL atau beri argumen alamat situs)'); return
    urls = [r['url'] for r in routes.routes() if r['url'] and r['url'] not in SKIP and not r['url'].startswith(SKIP_PREFIX)]
    body = ''.join('  <url><loc>%s%s</loc></url>\n' % (base, '' if u == '/' else u) for u in urls)
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + '</urlset>\n'
    io.open(os.path.join(routes.ROOT, 'sitemap.xml'), 'w', encoding='utf8', newline='\n').write(xml)
    io.open(os.path.join(routes.ROOT, 'robots.txt'), 'w', encoding='utf8', newline='\n').write(
        'User-agent: *\nAllow: /\nDisallow: /checkout\nDisallow: /invoice\nDisallow: /bookings/\n\nSitemap: %s/sitemap.xml\n' % base)
    print('sitemap.xml:', len(urls), 'URL ->', base)


if __name__ == '__main__':
    main()

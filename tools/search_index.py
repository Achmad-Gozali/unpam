"""Sisipkan indeks pencarian (destinasi + paket open trip) ke index.html untuk autocomplete kolom "Mau ke mana?".
Sumber data: tools/data.json. Hasil: <script type="application/json" id="ut-search-data"> di index.html (idempotent).
Dijalankan otomatis oleh build_all.py; manual: python tools/search_index.py"""
import json, os, re, io, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routes
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CAT = {'alam': 'Wisata Alam', 'petualangan': 'Petualangan', 'bahari': 'Wisata Bahari', 'budaya': 'Budaya & Sejarah', 'pulau': 'Pulau & Pantai'}


def thumb(path):
    sm = path.replace('.webp', '-sm.webp')
    return '/assets/' + (sm if os.path.exists(os.path.join(ROOT, 'assets', sm)) else path)


def build():
    d = json.load(open(os.path.join(ROOT, 'tools', 'data.json'), encoding='utf8'))
    items = []
    for x in d['destinations']:
        if not x.get('is_published', 1): continue
        url = routes.destination_url(x['slug'])
        assert os.path.exists(os.path.join(ROOT, routes.file_for_url(url))), url
        items.append({'t': 'd', 'n': x['name'], 'p': x['province'], 'u': url, 'i': thumb(x['cover_image']),
                      'x': json.loads(x.get('attractions') or '[]')})
    for x in d['trips']:
        if not x.get('is_published', 1): continue
        url = routes.trip_url(x['slug'])
        assert os.path.exists(os.path.join(ROOT, routes.file_for_url(url))), url
        items.append({'t': 'p', 'n': x['name'], 'p': x['province'], 'u': url, 'i': thumb(x['cover_image']),
                      'x': [x.get('location') or '', x.get('city') or '', CAT.get(x['category'], x['category'])] + json.loads(x.get('destinations') or '[]')})
    return items


def main():
    blob = json.dumps(build(), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    tag = '<script type="application/json" id="ut-search-data">' + blob + '</script>'
    f = os.path.join(ROOT, 'index.html')
    t = io.open(f, encoding='utf8', newline='').read()
    t2, n = re.subn(r'<script type="application/json" id="ut-search-data">.*?</script>', lambda m: tag, t, flags=re.S)
    if not n: t2 = t.replace('</body>', tag + '</body>', 1)
    if t2 != t: io.open(f, 'w', encoding='utf8', newline='').write(t2)
    print('indeks pencarian:', len(json.loads(blob.replace('<\\/', '</'))), 'item ->', 'index.html')


if __name__ == '__main__':
    main()

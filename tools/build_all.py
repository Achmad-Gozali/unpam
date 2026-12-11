"""Satu pintu build.
  python tools/build_all.py              # regenerasi HTML dari situs referensi (lihat build_site.py) + pasca-proses
  python tools/build_all.py --post-only  # hanya pasca-proses HTML yang sudah ada (tanpa situs referensi)
Pasca-proses (urutan tetap): optimize_html -> fa_subset -> search_index -> vercel_config -> bundle -> sitemap (hash + tulis ulang referensi HTML)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import optimize_html, fa_subset, bundle, search_index, vercel_config, sitemap

if __name__ == '__main__':
    if '--post-only' in sys.argv:
        optimize_html.run(); fa_subset.main(); search_index.main(); vercel_config.main(); bundle.main(); sitemap.main()
    else:
        import build_site
        build_site.main()   # sudah memanggil pasca-proses di akhir

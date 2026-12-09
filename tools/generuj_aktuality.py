#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Přegeneruje JEN sekci Aktuality z data/aktuality.json:
  - o-nas/aktuality.html
  - boxy se 3 nejnovějšími aktualitami na úvodní stránce (index.html,
    mezi značkami <!-- AKTUALITY:START --> / <!-- AKTUALITY:END -->)

Ostatní stránky nechává být (na rozdíl od generate_pages.py, který by
přepsal i ručně upravené stránky).

Spouští ho automaticky GitHub Actions (.github/workflows/aktuality.yml)
po každé změně data/aktuality.json. Jde spustit i ručně:
    python3 tools/generuj_aktuality.py
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from build_site import page, aktuality_section_html, aktuality_boxes_html, sorted_aktuality  # noqa: E402


def zkontroluj(posts):
    """Základní kontrola dat, aby rozbitý záznam neshodil web."""
    slugs = set()
    for p in posts:
        for key in ("slug", "category", "date", "title", "excerpt", "body_html"):
            if not p.get(key):
                raise SystemExit(f"Aktualita {p.get('slug') or p.get('title')!r}: chybí pole {key!r}")
        if p["slug"] in slugs:
            raise SystemExit(f"Duplicitní slug: {p['slug']!r}")
        slugs.add(p["slug"])
        if p.get("image") and not os.path.isfile(os.path.join(ROOT, "images", p["image"])):
            # Jen varování — chybějící obrázek nesmí zablokovat aktualizaci ostatních příspěvků.
            print(f"::warning::Aktualita {p['slug']!r}: obrázek images/{p['image']} neexistuje")


def generuj_stranku_aktualit():
    # Stejné parametry jako v generate_pages.py (sekce O NÁS).
    page(
        "o-nas/aktuality.html", 1,
        "o-nas/aktuality.html",
        "Aktuality — O nás | GMHS",
        "O nás", "Aktuality", "",
        "\n\n".join(aktuality_section_html(p, i) for i, p in enumerate(sorted_aktuality())),
        "Aktuality Gymnázia a Hudební školy hlavního města Prahy.",
    )


def aktualizuj_uvodni_stranku():
    path = os.path.join(ROOT, "index.html")
    with open(path, encoding="utf-8") as f:
        content = f.read()
    start_marker = "<!-- AKTUALITY:START -->"
    end_marker = "<!-- AKTUALITY:END -->"
    start = content.index(start_marker) + len(start_marker)
    end = content.index(end_marker)
    new_content = content[:start] + "\n" + aktuality_boxes_html(depth=0) + "\n" + content[end:]
    with open(path, "w", encoding="utf-8") as f:
        f.write(new_content)
    print("written index.html (aktuality boxy)")


if __name__ == "__main__":
    zkontroluj(sorted_aktuality())
    generuj_stranku_aktualit()
    aktualizuj_uvodni_stranku()

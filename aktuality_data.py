#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Datový zdroj pro sekci Aktuality.

Samotné příspěvky jsou od 12/2026 uložené v souboru data/aktuality.json,
aby je šlo přidávat a upravovat v editoru aktualit (zapisuje přímo na GitHub).
Tento modul je jen načte, takže build_site.py i generate_pages.py fungují
beze změny.

Po změně data/aktuality.json se stránka o-nas/aktuality.html a náhledové boxy
na úvodní stránce přegenerují:
  - automaticky přes GitHub Actions (.github/workflows/aktuality.yml),
  - nebo ručně:  python3 tools/generuj_aktuality.py
(Řazení podle data sestupně; při stejném datu zůstává pořadí ze souboru.)

Pole u každého příspěvku:
  slug      - jedinečný identifikátor (bez diakritiky a mezer), použije se
              jako kotva v URL (o-nas/aktuality.html#slug)
  category  - seznam s jednou nebo oběma hodnotami "gymnazium" a
              "hudebni-skola" — určuje štítek/y nad nadpisem
  date      - datum ve formátu "RRRR-MM-DD" (podle něj se řadí, nejnovější nahoře)
  title     - nadpis příspěvku
  excerpt   - krátký popis (1–2 věty) pro box na úvodní stránce
  body_html - plný text příspěvku (HTML, typicky jeden nebo více
              odstavců s třídou "aktualita-text")
  fb_url    - (volitelné) odkaz na původní příspěvek na Facebooku; pokud je
              vyplněn, pod textem se zobrazí tlačítko „Zobrazit na Facebooku“
  image     - (volitelné) jméno souboru obrázku uloženého ve složce images/
  image_alt - (volitelné) alternativní text k obrázku; není-li uveden,
              použije se title příspěvku
"""
import json
import os

_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "aktuality.json")

with open(_PATH, encoding="utf-8") as _f:
    AKTUALITY = json.load(_f)

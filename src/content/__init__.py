# -*- coding: utf-8 -*-
"""Page content, keyed by the page's path (see site.py).

Each entry is {"lede": {en, zh}, "body": {en, zh}} where the bodies are HTML
fragments. Both languages ship in every page; CSS reveals one.
"""

from . import home_about, happy, learn, outlook_work

PAGES = {}
for _module in (home_about, happy, learn, outlook_work):
    _dupes = PAGES.keys() & _module.PAGES.keys()
    if _dupes:
        raise KeyError(f"duplicate content keys: {sorted(_dupes)}")
    PAGES.update(_module.PAGES)

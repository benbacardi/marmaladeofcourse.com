AUTHOR = "Ben Cardy"
SITENAME = "Marmalade, of course"
SITEURL = ""

PATH = "content"

TIMEZONE = "Europe/London"

DEFAULT_LANG = "en"

FEED_ATOM = "feed.xml"
TAG_FEED_ATOM = "feeds/tag/{slug}.atom.xml"

DEFAULT_PAGINATION = 10

STATIC_PATHS = ["assets"]

THEME = "theme"
THEME_STATIC_DIR = ""

ARTICLE_URL = "/{date:%Y}/{date:%m}/{date:%d}/{slug}/"
ARTICLE_SAVE_AS = "{date:%Y}/{date:%m}/{date:%d}/{slug}/index.html"

PAGE_URL = "/{slug}/"
PAGE_SAVE_AS = "{slug}/index.html"
CATEGORY_URL = "/category/{slug}/"
CATEGORY_SAVE_AS = "/category/{slug}/index.html"
TAG_URL = "/tag/{slug}/"
TAG_SAVE_AS = "/tag/{slug}/index.html"

ARCHIVES_URL = "/archive/"
ARCHIVES_SAVE_AS = "archive/index.html"
CATEGORIES_URL = "/categories/"
CATEGORIES_SAVE_AS = "categories/index.html"
TAGS_URL = "/tags/"
TAGS_SAVE_AS = "tags/index.html"

MARKDOWN = {
    "extension_configs": {
        "markdown.extensions.extra": {},
        "markdown.extensions.admonition": {},
        "markdown.extensions.codehilite": {
            "css_class": "highlight",
        },
        "markdown.extensions.meta": {},
        "markdown.extensions.md_in_html": {},
        "smarty": {"smart_angled_quotes": "true"},
        "markdown.extensions.toc": {
            "permalink": "true",
        },
    }
}

import yaml
import hashlib
from datetime import datetime

ALMANAC = yaml.safe_load(open("almanac.yml").read())
CURRENT_YEAR = datetime.now().year


def file_hash(filename):
    return hashlib.md5(open(filename, "rb").read()).hexdigest()


STATIC_MANIFEST = {
    "reset.css": file_hash("theme/static/css/reset.css"),
    "syntax.css": file_hash("theme/static/css/syntax.css"),
    "style.css": file_hash("theme/static/css/style.css"),
    "drip.js": file_hash("theme/static/js/drip.js"),
    "lightbox.js": file_hash("theme/static/js/lightbox.js"),
}

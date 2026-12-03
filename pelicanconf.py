from pelican.settings import DEFAULT_CONFIG

AUTHOR = 'Anya'
SITENAME = 'My blog'
SITEURL = "https://anyyyyyaaaaa.github.io/my-blog"
PLUGINS = ['yaml_metadata']
MARKDOWN = {
    **DEFAULT_CONFIG['MARKDOWN'],
    'extensions': ['l2m4m:LaTeX2MathMLExtension'],
}
PATH = "content"
IGNORE_FILES = ['*.pyc', '.DS_Store']
TIMEZONE = 'Europe/Moscow'
STATIC_PATHS = ['images']
DEFAULT_LANG = 'ru'
THEME = 'my-theme'
# Feed generation is usually not desired when developing
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

# Blogroll
LINKS = [
    ("Pelican", "https://getpelican.com/"),
    ("Python.org", "https://www.python.org/"),
    ("Jinja2", "https://palletsprojects.com/p/jinja/"),
    ("You can modify those links in your config file", "#"),
]

# Social widget
SOCIAL = [
    ("You can add links in your config file", "#"),
    ("Another social link", "#"),
]

DEFAULT_PAGINATION = False

RELATIVE_URLS = True

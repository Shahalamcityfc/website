"""Publish complete English and Bahasa Malaysia routes from one content source."""
from html import escape
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import urlsplit
from translations_ms import TRANSLATIONS, PROPER_NAMES

UNKNOWN = set()
_NAMES = {name.casefold() for name in PROPER_NAMES}
MALAY_ASSETS = {
    'assets/club-profile/sacfc-2027-en.pdf': 'assets/club-profile/sacfc-2027-bm.pdf',
}


def translate(text):
    if not text.strip():
        return text
    leading = text[:len(text)-len(text.lstrip())]
    trailing = text[len(text.rstrip()):]
    value = text.strip()
    key = value.casefold()
    if key in TRANSLATIONS:
        result = TRANSLATIONS[key]
        if value.isupper():
            result = result.upper()
    elif key in _NAMES or not re.search('[A-Za-z]', value) or '@' in value:
        result = value
    elif value.endswith((' ↗', ' ↑')):
        result = translate(value[:-2]) + value[-2:]
    elif ' | Shah Alam City FC' in value:
        result = translate(value.split(' | ', 1)[0]) + ' | Shah Alam City FC'
    elif value.endswith(' — Shah Alam City FC'):
        result = translate(value[:-len(' — Shah Alam City FC')]) + ' — Shah Alam City FC'
    elif value.startswith('Open photo: '):
        result = 'Buka gambar: ' + translate(value[len('Open photo: '):])
    elif value.endswith(' logo') and value[:-5].casefold() in _NAMES:
        result = 'Logo ' + value[:-5]
    elif re.fullmatch(r'Enquire about U\d+', value):
        result = 'Pertanyaan ' + value.split()[-1]
    elif re.fullmatch(r'U\d+ Academy', value):
        result = 'Akademi ' + value.split()[0]
    elif re.fullmatch(r'U\d+ Development', value):
        result = 'Pembangunan ' + value.split()[0]
    elif re.fullmatch(r'U\d+ Youth', value):
        result = 'Belia ' + value.split()[0]
    elif re.fullmatch(r'Shah Alam City FC U\d+ academy team', value):
        result = 'Pasukan akademi ' + value.split()[4] + ' Shah Alam City FC'
    elif re.fullmatch(r'\d+ PHOTOS', value):
        result = value.split()[0] + ' GAMBAR'
    elif re.fullmatch(r'Showing \d+ of \d+ photos', value):
        parts = value.split()
        result = f'Memaparkan {parts[1]} daripada {parts[3]} gambar'
    elif re.fullmatch(r'U\d+(?: · U\d+)*', value):
        result = value
    elif value.endswith('.') and value[:-1].casefold() in TRANSLATIONS:
        result = translate(value[:-1]) + '.'
    else:
        UNKNOWN.add(value)
        result = value
    return leading + result + trailing


def language_switch(filename):
    return (f'<nav class="language-switch" aria-label="Choose website language">'
            f'<a href="{filename}?lang=en" lang="en" hreflang="en" data-locale="en" '
            f'aria-current="true" title="English">EN</a>'
            f'<a href="bm/{filename}?lang=ms" lang="ms" hreflang="ms" data-locale="ms" '
            f'title="Bahasa Malaysia">BM</a></nav>')


class MalayPage(HTMLParser):
    def __init__(self, filename, origin):
        super().__init__(convert_charrefs=True)
        self.filename = filename
        self.origin = origin
        self.parts = []
        self.skip_text = 0

    def handle_decl(self, decl):
        self.parts.append('<!' + decl + '>')

    def handle_starttag(self, tag, attrs, *, self_closing=False):
        values = dict(attrs)
        if tag == 'html':
            values['lang'] = 'ms'
        if tag in ('script', 'style') and not self_closing:
            self.skip_text += 1
        for key in ('alt', 'aria-label', 'placeholder', 'data-caption'):
            if values.get(key):
                values[key] = translate(values[key])
        if tag == 'meta':
            if values.get('name') == 'description' or values.get('property') in ('og:title', 'og:description'):
                values['content'] = translate(values.get('content', ''))
            if values.get('property') == 'og:locale':
                values['content'] = 'ms_MY'
            if values.get('property') == 'og:image':
                asset = values['content'].removeprefix(self.origin + '/')
                if asset in MALAY_ASSETS:
                    values['content'] = self.origin + '/' + MALAY_ASSETS[asset]
        for key in ('src', 'data-photo', 'href'):
            value = values.get(key, '')
            if value and not urlsplit(value).scheme and not value.startswith(('#', '//', '/')):
                if key != 'href' or not urlsplit(value).path.endswith('.html'):
                    asset, separator, query = value.partition('?')
                    values[key] = '../' + MALAY_ASSETS.get(asset, asset) + separator + query
        if values.get('data-locale'):
            locale = values['data-locale']
            values['href'] = ('../' if locale == 'en' else '') + self.filename + '?lang=' + locale
            values.pop('aria-current', None)
            if locale == 'ms':
                values['aria-current'] = 'true'
        if tag == 'link' and values.get('rel') == 'canonical':
            values['href'] = self.origin + '/bm/' + ('' if self.filename == 'index.html' else self.filename)
        rendered = ''.join(' ' + key + (f'="{escape(value, quote=True)}"' if value is not None else '') for key, value in values.items())
        ending = '/>' if self_closing else '>'
        self.parts.append('<' + tag + rendered + ending)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs, self_closing=True)

    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.skip_text -= 1
        self.parts.append('</' + tag + '>')

    def handle_data(self, data):
        self.parts.append(data if self.skip_text else escape(translate(data), quote=False))

    def handle_comment(self, data):
        self.parts.append('<!--' + data + '-->')


def write_bilingual_page(root, filename, html, origin):
    path = '' if filename == 'index.html' else filename
    seo = (f'<link rel="canonical" href="{origin}/{path}">'
           f'<link rel="alternate" hreflang="en" href="{origin}/{path}">'
           f'<link rel="alternate" hreflang="ms" href="{origin}/bm/{path}">'
           f'<link rel="alternate" hreflang="x-default" href="{origin}/{path}">')
    html = html.replace('</head>', seo + '</head>')
    (root / filename).write_text(html)
    parser = MalayPage(filename, origin)
    parser.feed(html)
    malay = root / 'bm'
    malay.mkdir(exist_ok=True)
    (malay / filename).write_text(''.join(parser.parts))


def assert_complete():
    if UNKNOWN:
        raise ValueError('Missing Malay translations:\n' + '\n'.join(sorted(UNKNOWN)))

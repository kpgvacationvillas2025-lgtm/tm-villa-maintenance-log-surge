#!/usr/bin/env python3
"""Prepare only public static files for the approved Surge domain. No network access."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import json
import os
import re
import xml.etree.ElementTree as ET

APPROVED_DOMAIN = 'villa-care.kpgvacationvillas.com'
PUBLIC_FILES = ('index.html', 'robots.txt', 'sitemap.xml')

class CanonicalParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.canonicals = []
        self.script_sources = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'link' and attrs.get('rel') == 'canonical':
            self.canonicals.append(attrs.get('href'))
        if tag == 'script' and attrs.get('src'):
            self.script_sources.append(attrs['src'])

def main():
    domain = os.environ.get('SURGE_DOMAIN', APPROVED_DOMAIN)
    if domain != APPROVED_DOMAIN or not re.fullmatch(r'[a-z0-9]+(?:[a-z0-9-]*[a-z0-9])?(?:\.[a-z0-9]+(?:[a-z0-9-]*[a-z0-9])?)+', domain):
        raise SystemExit('Deployment target must be the approved villa-care.kpgvacationvillas.com domain.')
    base_url = 'https://' + domain
    if urlsplit(base_url).hostname != APPROVED_DOMAIN:
        raise SystemExit('Invalid deployment target.')
    root = Path(__file__).resolve().parent
    stage = root / '.publish'
    stage.mkdir(exist_ok=True)
    if any(p.name not in PUBLIC_FILES for p in stage.iterdir()):
        raise SystemExit('Staging directory contains unexpected files; start from a clean checkout.')
    contents = {}
    for name in PUBLIC_FILES:
        text = (root / name).read_text(encoding='utf-8').replace('__SITE_URL__', base_url)
        if '__SITE_URL__' in text:
            raise SystemExit('Unresolved site URL token.')
        contents[name] = text
    parser = CanonicalParser()
    parser.feed(contents['index.html'])
    if parser.canonicals != [base_url + '/']:
        raise SystemExit('The canonical URL does not match the approved domain.')
    if parser.script_sources:
        raise SystemExit('The browser transport must contain inline JavaScript only.')
    sitemap = ET.fromstring(contents['sitemap.xml'])
    locations = [el.text for el in sitemap.findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
    if locations != [base_url + '/']:
        raise SystemExit('Sitemap locations do not match the approved domain.')
    if 'Sitemap: ' + base_url + '/sitemap.xml' not in contents['robots.txt']:
        raise SystemExit('robots.txt does not point to the approved sitemap.')
    for name, text in contents.items():
        (stage / name).write_text(text, encoding='utf-8')
    print(json.dumps({'prepared':list(PUBLIC_FILES),'domain':domain,'output':'.publish','network_requests':0}))

if __name__ == '__main__':
    main()

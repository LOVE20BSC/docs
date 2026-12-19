import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = []
        self.feed(path.read_text(encoding='utf-8'))
        self.close()

    def handle_starttag(self, tag, attributes):
        for name, value in attributes:
            if name == 'id':
                self.ids.add(value)
            elif name in ('href', 'src') and value:
                self.links.append(value)


root = Path(sys.argv[1]).resolve()
prefix = sys.argv[2] if len(sys.argv) > 2 else '/docs/'
base = 'https://love20bsc.github.io' + prefix
pages = {path: Page(path) for path in root.rglob('*.html')}
links = {path: page.links for path, page in pages.items()}
for index in root.rglob('llms.txt'):
    links[index] = re.findall(r'\]\(([^)]+)\)', index.read_text(encoding='utf-8'))
edges = {path: set() for path in pages}
errors = []
checked = fragments = 0

for path, targets in links.items():
    source = path.relative_to(root).as_posix()
    for href in targets:
        url = urlsplit(urljoin(base + source, href))
        if url.hostname != 'love20bsc.github.io' or not url.path.startswith(prefix):
            continue
        target = root / unquote(url.path[len(prefix):])
        if target.is_dir():
            target = target / 'index.html'
        checked += 1
        if not target.is_file():
            errors.append(f'{source} -> missing {href}')
            continue
        if target in pages and path in pages:
            edges[path].add(target)
        if url.fragment and target in pages:
            fragments += 1
            if unquote(url.fragment) not in pages[target].ids:
                errors.append(f'{source} -> missing anchor {href}')

if root / 'index.html' not in pages:
    sys.exit(f'Missing home page in {root}')
pending = [root / 'index.html']
visited = set()
while pending:
    current = pending.pop()
    if current not in visited:
        visited.add(current)
        pending.extend(edges[current])
for path in sorted(pages.keys() - visited):
    errors.append(f'Not reachable from the home page: {path.relative_to(root)}')

if errors:
    sys.exit('\n'.join(errors))
print(f'{len(pages)} pages, {checked} internal links and assets, {fragments} fragments checked')

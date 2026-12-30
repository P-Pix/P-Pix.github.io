"""Static responsive contract. It does NOT measure layout or browser zoom."""
from pathlib import Path
from lxml import html
import re

root = Path(__file__).resolve().parents[1]
en_pages = sorted((root / "en").rglob("*.html"))
assert len(en_pages) == 18
style = (root / "src/css/style.css").read_text()
script = (root / "src/js/script.js").read_text()
labs = (root / "demos/assets/editorial.css").read_text()
assert '(min-width: 1101px)' in script
assert re.search(r'@media \(max-width: 1100px\)\s*\{\s*\.site-header', style)
assert 'overflow-x: hidden' not in style and 'overflow-x:hidden' not in labs
assert 'orientation: landscape' in labs

pre_count = 0
for en in en_pages:
    fr = root / en.relative_to(root / "en")
    for path in (fr, en):
        doc = html.parse(str(path))
        viewport = doc.xpath('//meta[@name="viewport"]/@content')
        assert len(viewport) == 1 and 'width=device-width' in viewport[0], path
        assert 'user-scalable=no' not in viewport[0] and 'maximum-scale=1' not in viewport[0], path
        assert doc.xpath('//button[@class="menu-toggle"]/@aria-controls') == ['primary-nav'], path
        assert len(doc.xpath('//nav[@id="primary-nav"]//a[@data-language-switch]')) == 1, path
        for pre in doc.xpath('//pre[@class="hexdump"] | //div[contains(@class,"command-block")]//pre'):
            assert pre.get('tabindex') == '0', path
            pre_count += 1
        if path.parent.name == 'tetris' and path.name == 'index.html':
            assert len(doc.xpath('//div[@class="play-board-controls"]//div[@class="play-board-frame"]/canvas[@id="tt-board"]')) == 1
            assert len(doc.xpath('//div[@class="play-board-frame"]//div[@id="tt-overlay"]')) == 1
            assert sorted(doc.xpath('//div[@class="play-board-controls"]//button/@data-tetris-action')) == ['0','1','2','4','5','6']
        if path.parent.name == 'neural' and path.name == 'index.html':
            assert doc.xpath('//canvas[@id="nn-canvas"]/@width') == ['520']
            assert doc.xpath('//canvas[@id="nn-canvas"]/@height') == ['520']
            assert len(doc.xpath('//button[@id="nn-add"]')) == 1
print(f'PASS static responsive contract: {2*len(en_pages)} pages, {pre_count} focusable technical blocks')

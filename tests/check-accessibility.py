"""Static accessibility contract for the main FR/EN pages; not WCAG conformance."""
from pathlib import Path
from collections import Counter
import sys
from lxml import html

root = Path(__file__).resolve().parents[1]
issues = []
counts = Counter()

def check(condition, page, detail):
    if not condition:
        issues.append((str(page.relative_to(root)), detail))

def name(node):
    return (node.get("aria-label") or node.get("aria-labelledby") or node.text_content()).strip()

for english in sorted((root / "en").rglob("*.html")):
    for page in [root.joinpath(*english.relative_to(root).parts[1:]), english]:
        doc = html.parse(str(page))
        counts["pages"] += 1
        lang = "en" if page == english else "fr"
        check(doc.getroot().get("lang") == lang, page, "root language")
        mains = doc.xpath("//main")
        check(len(mains) == 1, page, "one main")
        if mains:
            check(mains[0].get("tabindex") == "-1", page, "main focus target")
            check(bool(doc.xpath('//a[contains(@class,"skip-link") and @href=$target]', target="#"+mains[0].get("id",""))), page, "skip link")
        check(len(doc.xpath("//h1")) == 1, page, "one H1")
        headings = [int(el.tag[1]) for el in doc.xpath("//h1|//h2|//h3|//h4|//h5|//h6")]
        check(all(b <= a+1 for a,b in zip(headings, headings[1:])),page,"heading level jump")
        ids=doc.xpath("//@id")
        check(len(set(ids))==len(ids),page,"duplicate IDs")
        for el in doc.xpath("//*[@aria-labelledby or @aria-describedby or @aria-controls]"):
            for attr in ("aria-labelledby","aria-describedby","aria-controls"):
                for identifier in el.get(attr,"").split():
                    check(identifier in ids,page,f"unresolved {attr}: {identifier}")
        for el in doc.xpath("//img"):
            counts["images"] += 1
            check("alt" in el.attrib,page,"missing alt")
        for el in doc.xpath("//button|//a[@href]"):
            counts["named controls/links"] += 1
            check(bool(name(el) or el.xpath('.//img[string-length(@alt)>0]')),page,"missing name")
        for el in doc.xpath("//input|//select|//textarea"):
            counts["fields"] += 1
            check(bool(el.get("aria-label") or el.get("aria-labelledby") or el.xpath("ancestor::label") or (el.get("id") and doc.xpath("//label[@for=$id]",id=el.get("id")))),page,"unlabelled field")
        for el in doc.xpath("//video"):
            counts["videos"] += 1
            check("controls" in el.attrib and "autoplay" not in el.attrib and bool(el.get("aria-describedby")),page,"video controls/description")
        for el in doc.xpath("//canvas"):
            counts["canvases"] += 1
            check(bool(el.get("aria-label") and el.get("aria-describedby") and el.text_content().strip()),page,"canvas name and description")
        for el in doc.xpath('//a[contains(@href,".pdf")]'):
            counts["PDF links"] += 1
            check(el.get("type")=="application/pdf" and bool(el.get("hreflang")) and "PDF" in name(el),page,"PDF format/language")
        for el in doc.xpath('//*[@role="tab"]'):
            counts["tabs"] += 1
            check(el.tag=="button" and el.get("aria-selected") in ("true","false"),page,"native tab button")
            if el.get("aria-selected")=="false":
                check(el.get("tabindex")=="-1",page,"inactive tab not removed from sequential focus")
for page,detail in issues: print("FAIL",page,detail)
print(dict(counts),"issues:",len(issues))
sys.exit(bool(issues))

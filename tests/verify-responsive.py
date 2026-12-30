"""Optional real Chromium qualification (Playwright installed only for testing).
Run on either version: python3 tests/verify-responsive.py --root DIR --output DIR
Set --chromium if using a system executable. No site dependency or deployment.
"""
import argparse
from contextlib import contextmanager
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import threading
from urllib.parse import urlsplit, urljoin, parse_qs
import sys

WIDTHS = (320, 375, 390, 768, 1024, 1280, 1440, 1920)
DEMOS = ("telemetry", "mission", "binary", "bus", "embedded", "scangui")
REPRESENTATIVE = {
    "index.html", "src/html/projets-professionnels.html", "src/html/projets.html",
    "src/html/projet-telemetrie.html", "src/html/orchestration-ia.html", "src/html/cv.html", "src/html/contact.html",
    "demos/index.html", "demos/tetris/index.html", "demos/neural/index.html",
}

class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_):
        pass

@contextmanager
def serve(root, csp=False):
    pairs = {p.relative_to(root).as_posix() for p in (root / "en").rglob("*.html")}
    paths = pairs | {p.removeprefix("en/") for p in pairs}
    class Handler(QuietHandler):
        def end_headers(self):
            path = urlsplit(self.path).path.lstrip("/")
            if path.endswith("/") or not path:
                path += "index.html"
            if csp and path in paths:
                self.send_header("Content-Security-Policy",
                    "default-src 'self'; script-src 'self' 'wasm-unsafe-eval'; "
                    "style-src 'self' 'unsafe-inline'; img-src 'self' data:; "
                    "media-src 'self'; connect-src 'self'; font-src 'self'; "
                    "object-src 'none'; base-uri 'self'; form-action 'self'")
            super().end_headers()
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Handler, directory=root))
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}/"
    finally:
        server.shutdown()
        server.server_close()
        thread.join()

def dimensions(page):
    return page.evaluate("""() => ({
      viewport: document.documentElement.clientWidth,
      document: Math.max(document.documentElement.scrollWidth,document.body.scrollWidth),
      offenders: Array.from(document.querySelectorAll('body *')).filter(e => {
        const r=e.getBoundingClientRect();
        if (!r.width || !r.height || e.closest('[hidden],.sr-only,.skip-link')) return false;
        if(r.right <= document.documentElement.clientWidth+1 && r.left >= -1) return false;
        for(let p=e.parentElement;p && p!==document.body;p=p.parentElement){
          if(['auto','scroll','hidden','clip'].includes(getComputedStyle(p).overflowX))return false;
        }
        return true;
      }).slice(0,12).map(e => e.id || e.className?.baseVal || e.className || e.tagName)
    })""")

def inspect(page, url, rows, check, capture=None):
    errors = []
    def on_error(error):
        errors.append(str(error))
    def on_console(message):
        if message.type == "error" and ("Content Security Policy" in message.text or "violates the following" in message.text):
            errors.append(message.text)
    page.on("pageerror", on_error)
    page.on("console", on_console)
    try:
        response = page.goto(url, wait_until="load")
        if not response or not response.ok:
            raise RuntimeError("HTTP failure")
        if "/demos/tetris/" in url:
            page.locator("#tt-reset:not([disabled])").wait_for()
        elif "/demos/neural/" in url:
            page.locator("#nn-step:not([disabled])").wait_for()
        elif "/demos/index.html" in url:
            if parse_qs(urlsplit(url).query).get("demo") == ["scangui"]:
                page.locator("#panel-scangui:not([hidden])").wait_for()
                assert int(page.locator("#scan-counter").inner_text().split()[0]) > 0
            else:
                page.locator("#engine-led.is-ready").wait_for()
        data = dimensions(page)
        if capture:
            page.screenshot(path=str(capture), full_page=True, animations="disabled")
        rows.append(dict(check=check, url=urlsplit(url).path, requested=page.viewport_size,
                         **data, errors=errors,
                         passed=data["document"] <= data["viewport"] + 1 and not errors))
    except Exception as error:
        rows.append(dict(check=check, url=url, viewport=page.viewport_size,
                         passed=False, error=str(error), errors=errors))
    finally:
        page.remove_listener("pageerror", on_error)
        page.remove_listener("console", on_console)

def action(page, selector, touch):
    target = page.locator(selector).first
    target.tap() if touch else target.click()

def labs(page, base, lang, rows, touch):
    prefix = "en/" if lang == "en" else ""
    for demo in DEMOS:
        url = base + prefix + "demos/index.html?demo=" + demo
        inspect(page, url, rows, f"{lang}-{demo}")
        try:
            if demo == "telemetry":
                before = page.locator("#stgs-result").inner_text()
                action(page, "#stgs-corrupt", touch)
                assert page.locator("#stgs-result").inner_text() != before
                action(page, "#stgs-restore", touch)
                assert page.locator("#stgs-result").inner_text() == before
            elif demo == "mission":
                page.locator("#mcps-input").fill("CONNECT")
                page.locator("#mcps-input").press("Enter")
                assert "CONNECT" in page.locator("#mcps-lines").inner_text()
            elif demo == "binary":
                before = page.locator("#queue-fill").inner_text()
                action(page, "#queue-produce", touch)
                assert page.locator("#queue-fill").inner_text() != before
                action(page, "#queue-consume", touch)
            elif demo in ("bus", "embedded"):
                stem = "bus" if demo == "bus" else "edds"
                before = page.locator(f"#{stem}-result").inner_text()
                action(page, f"#{stem}-corrupt", touch)
                assert page.locator(f"#{stem}-result").inner_text() != before
            else:
                page.locator("#scan-query").fill("qqqq_nonexistent_zzzz")
                assert "0" in page.locator("#scan-counter").inner_text()
            rows.append(dict(check=f"{lang}-{demo}-interaction", passed=True))
        except Exception as error:
            rows.append(dict(check=f"{lang}-{demo}-interaction", passed=False, error=str(error)))
    for game in ("tetris", "neural"):
        inspect(page, base + prefix + f"demos/{game}/index.html", rows, f"{lang}-{game}")
        try:
            if game == "tetris":
                assert page.locator("#tt-board").bounding_box()["width"] <= page.viewport_size["width"]
                before = int(page.locator("#tt-pieces").inner_text())
                action(page, '[data-tetris-action="5"]', touch)
                assert int(page.locator("#tt-pieces").inner_text()) > before
                action(page, "#tt-pause", touch)
                assert page.locator("#tt-pause").inner_text() in ("Reprendre", "Resume")
            else:
                action(page, "#nn-step", touch)
                assert int(page.locator("#nn-epoch").inner_text()) == 10
                action(page, "#nn-add", touch)
                box = page.locator("#nn-canvas").bounding_box()
                assert abs(box["width"] - box["height"]) < 2
            rows.append(dict(check=f"{lang}-{game}-interaction", passed=True))
        except Exception as error:
            rows.append(dict(check=f"{lang}-{game}-interaction", passed=False, error=str(error)))

def nav(page, base, prefix, rows, js=True):
    try:
        page.goto(base+prefix+"demos/index.html?demo=bus#lab-content", wait_until="load")
        button = page.locator(".menu-toggle")
        switch = page.locator("[data-language-switch]")
        if js:
            if button.is_visible():
                button.focus()
                button.press("Enter")
                assert button.get_attribute("aria-expanded") == "true"
                assert switch.is_visible()
                switch.press("Escape")
                assert button.get_attribute("aria-expanded") == "false"
                assert button.evaluate("(e)=>document.activeElement===e")
                button.press("Space")
            assert "?demo=bus#lab-content" in switch.get_attribute("href")
        else:
            assert switch.is_visible()
        target = urljoin(page.url, switch.get_attribute("href"))
        switch.click()
        assert page.url == target
        rows.append(dict(check=f"navigation-{prefix or 'fr'}-js={js}", passed=True))
    except Exception as error:
        rows.append(dict(check=f"navigation-{prefix or 'fr'}-js={js}", passed=False, error=str(error)))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--chromium", type=Path)
    parser.add_argument("--csp", action="store_true", help="Test candidate CSP on principal pages via local HTTP headers")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    rows = []
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            options = {"headless": True}
            if args.chromium:
                options["executable_path"] = str(args.chromium)
            try:
                browser = pw.chromium.launch(**options)
            except Exception as error:
                raise RuntimeError(f"Chromium launch failed: {error}") from error
            with serve(args.root.resolve(), args.csp) as base:
                request = browser.new_context().request
                for filename in ("cv-cpp-linux.pdf","cv-fullstack.pdf","cv-cpp-linux-en.pdf","cv-fullstack-en.pdf"):
                    response = request.get(base+"assets/pdf/"+filename)
                    rows.append(dict(check="CV HTTP "+filename,passed=response.ok and response.body().startswith(b"%PDF-")))
                paths = sorted(p.relative_to(args.root / "en").as_posix()
                               for p in (args.root / "en").rglob("*.html"))
                for width in WIDTHS:
                    height = 800 if width <= 390 else 1024 if width == 768 else 900
                    context = browser.new_context(viewport={"width": width, "height": height})
                    page = context.new_page()
                    page.set_default_timeout(10000)
                    for prefix in ("", "en/"):
                        for path in paths:
                            capture = None
                            if width in (320, 390, 768, 1440) and path in REPRESENTATIVE:
                                capture = args.output / f"{prefix.strip('/') or 'fr'}-{width}-{path.replace('/', '_')}.png"
                            inspect(page, base+prefix+path, rows, "page-layout", capture)
                        # All six panels at every width, not just the default telemetry panel.
                        for demo in DEMOS[1:]:
                            inspect(page, base+prefix+"demos/index.html?demo="+demo, rows, "panel-layout")
                        if width in (320, 1024, 1440):
                            nav(page, base, prefix, rows)
                    context.close()
                for width, height in ((320,568),(390,844),(844,390)):
                    context=browser.new_context(viewport={"width":width,"height":height}, has_touch=True, is_mobile=True)
                    page=context.new_page()
                    for lang in ("fr","en"):
                        labs(page,base,lang,rows,True)
                    context.close()
                # Reduced CSS viewport is a reflow proxy; NOT actual browser zoom.
                for zoom in (1.25,1.5,2):
                    context=browser.new_context(viewport={"width":round(1280/zoom),"height":round(900/zoom)})
                    page=context.new_page()
                    for prefix in ("","en/"):
                        for path in REPRESENTATIVE:
                            inspect(page,base+prefix+path,rows,f"reflow-proxy-{zoom}")
                    context.close()
                context=browser.new_context(viewport={"width":320,"height":568},java_script_enabled=False)
                for prefix in ("","en/"):
                    nav(context.new_page(),base,prefix,rows,False)
                context.close()
            browser.close()
    except Exception as error:
        (args.output/"results.json").write_text(json.dumps({"status":"BLOCKED","error":str(error),"checks":rows},indent=2))
        print("BLOCKED:",error,file=sys.stderr)
        return 2
    failed = sum(not r["passed"] for r in rows)
    (args.output/"results.json").write_text(json.dumps({"status":"FAIL" if failed else "PASS","checks":rows},indent=2))
    print(f"{len(rows)} browser checks, {failed} failed. Examine the captures manually.")
    return int(bool(failed))

if __name__ == "__main__":
    sys.exit(main())

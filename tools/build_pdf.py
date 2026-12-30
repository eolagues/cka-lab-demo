"""Builds the site and prints it to docs/cka-lab-demo.pdf. Run from the repo root, with Google Chrome installed:
pip install -r requirements.txt playwright && python tools/build_pdf.py"""
import functools, http.server, subprocess, sys, threading
from playwright.sync_api import sync_playwright
subprocess.run([sys.executable, "-m", "mkdocs", "build", "-q"], check=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory="site"))
threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome"); g = b.new_page(color_scheme="light")
    g.goto(f"http://127.0.0.1:{srv.server_port}/print_page.html", wait_until="networkidle")
    g.evaluate("()=>Promise.all([...document.images].map(i=>{i.loading='eager';return i.decode().catch(()=>0)}))")
    g.pdf(path="docs/cka-lab-demo.pdf", format="A4", print_background=True, outline=True, tagged=True, margin={"top": "16mm", "bottom": "16mm", "left": "14mm", "right": "14mm"})
    b.close()

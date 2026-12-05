"""Capture one MWB1 screen: full-page screenshot, interactive elements, API calls, console errors.

Usage (from the repository root):
  uv run --no-project --with playwright==1.49.1 python docs/mwb1-ui/tools/capture.py \
      <ID> <route> [--state NAME] [--do STEP ...] [--width PX] [--wait MS] [--viewport-only]

STEP, run in order before the capture:
  click:<selector>   fill:<selector>|<value>   press:<key>   hover:<selector>   wait:<ms>
Selectors are Playwright selectors, e.g. 'text=Create', 'role=button[name="Save"]', '#open_sidebar'.
The app has a wide layout (side nav) from 1500 px and a drawer layout below; default width 1600.

Writes docs/mwb1-ui/img/<ID>[-<state>].png and docs/mwb1-ui/captures/<ID>[-<state>].json.
Logs in once as the local admin and reuses the session (captures/.auth.json, not committed).
"""
import argparse
import json
import pathlib

from playwright.sync_api import sync_playwright

BASE = "http://localhost:3000"
API = "http://localhost:8000"
USER, PASSWORD = "admin@example.com", "admin"
ROOT = pathlib.Path(__file__).resolve().parents[1]
IMG, CAP = ROOT / "img", ROOT / "captures"
AUTH = CAP / ".auth.json"

# Interactive nodes, as the user can reach them; used for the element table and its check.
INTERACTIVE_JS = """() => {
  const sel = 'a[href], button, input, select, textarea, [role=button], [role=tab], [role=link],'
            + '[role=menuitem], [role=checkbox], [role=switch], [role=combobox], [tabindex]:not([tabindex="-1"])';
  const seen = new Set();
  return [...document.querySelectorAll(sel)].filter(e => {
    if (seen.has(e)) return false; seen.add(e);
    const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none';
  }).map(e => {
    const r = e.getBoundingClientRect();
    return {
      tag: e.tagName.toLowerCase(), role: e.getAttribute('role'), type: e.getAttribute('type'),
      text: (e.innerText || e.value || '').trim().replace(/\\s+/g, ' ').slice(0, 120),
      aria: e.getAttribute('aria-label'), name: e.getAttribute('name'), href: e.getAttribute('href'),
      title: e.getAttribute('title'), disabled: e.disabled || e.getAttribute('aria-disabled') === 'true',
      x: Math.round(r.x), y: Math.round(r.y + window.scrollY), w: Math.round(r.width), h: Math.round(r.height),
    };
  }).sort((a, b) => a.y - b.y || a.x - b.x);
}"""


def login(browser):
    ctx = browser.new_context(viewport={"width": 1440, "height": 900})
    page = ctx.new_page()
    page.goto(f"{BASE}/auth/jwt/login")
    page.fill("input[name=username]", USER)
    page.fill("input[name=password]", PASSWORD)
    page.click("button[type=submit]")
    page.wait_for_url(lambda u: "/auth/" not in u, timeout=60000)
    ctx.storage_state(path=str(AUTH))
    ctx.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("id")
    ap.add_argument("route")
    ap.add_argument("--state")
    ap.add_argument("--do", action="append", default=[], help="step run in order before capture (see module doc)")
    ap.add_argument("--wait", type=int, default=1500, help="extra ms after network idle")
    ap.add_argument("--width", type=int, default=1600)
    ap.add_argument("--viewport-only", action="store_true", help="screenshot the viewport, not the full page")
    ap.add_argument("--anon", action="store_true", help="no session (logged-out pages)")
    a = ap.parse_args()
    IMG.mkdir(exist_ok=True)
    CAP.mkdir(exist_ok=True)
    name = a.id + (f"-{a.state}" if a.state else "")

    with sync_playwright() as p:
        browser = p.chromium.launch()
        if not AUTH.exists() and not a.anon:
            login(browser)
        vp = {"width": a.width, "height": 900}
        ctx = browser.new_context(viewport=vp, storage_state=None if a.anon else str(AUTH))
        page = ctx.new_page()
        api_calls, console, failed = [], [], []
        page.on("response", lambda r: api_calls.append(
            {"method": r.request.method, "url": r.url.replace(API, ""), "status": r.status})
            if r.url.startswith(API) else None)
        page.on("console", lambda m: console.append({"type": m.type, "text": m.text[:500]})
                if m.type in ("error", "warning") else None)
        page.on("pageerror", lambda e: failed.append(str(e)[:500]))

        url = a.route if a.route.startswith("http") else BASE + a.route  # absolute URL e.g. the Swagger UI
        page.goto(url, wait_until="networkidle", timeout=120000)
        if "/auth/" in page.url and not a.anon:  # session expired: log in again and retry once
            login(browser)
            ctx.close()
            ctx = browser.new_context(viewport=vp, storage_state=str(AUTH))
            page = ctx.new_page()
            page.goto(url, wait_until="networkidle", timeout=120000)
        for step in a.do:
            kind, _, arg = step.partition(":")
            if kind == "click":
                page.click(arg, timeout=30000)
            elif kind == "fill":
                sel, _, val = arg.rpartition("|")
                page.fill(sel, val, timeout=30000)
            elif kind == "press":
                page.keyboard.press(arg)
            elif kind == "hover":
                page.hover(arg, timeout=30000)
            elif kind == "wait":
                page.wait_for_timeout(int(arg))
            else:
                raise SystemExit(f"unknown step {step!r}")
            page.wait_for_load_state("networkidle")
        page.wait_for_timeout(a.wait)

        page.screenshot(path=str(IMG / f"{name}.png"), full_page=not a.viewport_only)
        out = {
            "id": a.id, "state": a.state, "route": a.route, "final_url": page.url.replace(BASE, ""),
            "title": page.title(), "steps": a.do, "width": a.width,
            "elements": page.evaluate(INTERACTIVE_JS),
            "api_calls": api_calls, "console": console, "page_errors": failed,
        }
        (CAP / f"{name}.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
        print(f"{name}: {len(out['elements'])} elements, {len(api_calls)} API calls, "
              f"{sum(c['status'] >= 400 for c in api_calls)} failed, {len(console)} console, {len(failed)} page errors")
        browser.close()


if __name__ == "__main__":
    main()

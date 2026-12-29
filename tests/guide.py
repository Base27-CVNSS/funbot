"""Run with Playwright Chromium after installing the browser."""
from pathlib import Path
from playwright.sync_api import sync_playwright

url = (Path(__file__).resolve().parents[1] / "docs/index.html").as_uri()
with sync_playwright() as p:
    browser = p.chromium.launch()
    for w in [320, 390, 768, 1024, 1440]:
        page = browser.new_page(viewport={"width":w, "height":840}, reduced_motion='reduce')
        errors = []
        page.on("pageerror",lambda exc: errors.append(exc))
        page.goto(url)
        page.evaluate("document.fonts.ready")
        for i, link in enumerate(page.locator('.steps a').all()):
            link.click()
            page.locator('article').nth(i).wait_for(state='visible')
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'), w
            page.check('#done')
        assert page.inner_text("#count") == '6/6 bước'
        page.locator('.steps a').first.click()
        page.check('#part1')
        page.reload()
        assert page.is_checked('#part1') and page.is_checked('#done')
        page.click('#next')
        page.locator('#co-khi').wait_for(state='visible')
        assert not errors, errors
        print('PASS: 6 steps, progress, navigation and width',w)
        page.close()
    browser.close()

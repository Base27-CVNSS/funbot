# Copyright (c) 2026 Long Ngo · SPDX-License-Identifier: MIT
"""Check the handbook in the Playwright browser selected by BROWSER."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

url = (Path(__file__).resolve().parents[1] / "docs/index.html").as_uri()
with sync_playwright() as p:
    browser = getattr(p, os.getenv('BROWSER', 'chromium')).launch()
    for w in [320, 390, 768, 844, 1024, 1440]:
        page = browser.new_page(viewport={"width":w, "height":390 if w==844 else 840}, reduced_motion='reduce')
        errors = []
        page.on("pageerror",lambda exc: errors.append(exc))
        page.goto(url)
        page.evaluate("document.fonts.ready.then(()=>true)")
        assert 'Long Ngo phát triển' in page.locator('footer').inner_text()
        assert 'Giấy phép MIT' in page.locator('footer').inner_text()
        assert page.locator('.machine img').evaluate('img=>img.naturalWidth>0')
        assert page.evaluate("new Set([...document.querySelectorAll('[id]')].map(x=>x.id)).size === document.querySelectorAll('[id]').length")
        page.evaluate("window.print=()=>window.printRequested=true")
        page.click('#print')
        assert page.evaluate('window.printRequested')
        page.emulate_media(media='print')
        assert page.locator('article:visible').count()==6
        page.emulate_media(media='screen')
        page.get_by_role("button",name="Xoay phải 45 độ").click()
        page.get_by_role("button",name="Tiến một ô").click()
        assert '45°' in page.inner_text('#reading')
        assert page.locator('#trail').get_attribute('points') == '220,160 248.28,131.72'
        page.get_by_role("button",name="Đặt lại").click()
        assert page.locator('#trail').get_attribute('points')=='220,160'
        for i, link in enumerate(page.locator('.steps a').all()):
            link.click()
            page.locator('article').nth(i).wait_for(state='visible')
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'), w
            page.check('#done')
        assert page.inner_text("#count") == '6/6 bước'
        page.locator('.steps a').first.click()
        page.check('#part1')
        page.reload()
        if page.evaluate('''() => {try {return !!localStorage.getItem("funbot-v1")} catch {return false}}'''):
            assert page.is_checked('#part1') and page.is_checked('#done')
        else:
            assert 'chặn lưu' in page.inner_text('#saveStatus')
        page.click('#next')
        page.locator('#co-khi').wait_for(state='visible')
        assert not errors, errors
        print('PASS: 6 steps, progress, navigation and width',w)
        page.close()
    browser.close()

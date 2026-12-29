"""End-to-end WebRTC. No real microphone, cameras, motors or network service required."""
from pathlib import Path
from playwright.sync_api import sync_playwright

page = (Path(__file__).resolve().parents[1] / "docs/teleop/RoBartLAN.html").as_uri()
with sync_playwright() as p:
    browser = p.chromium.launch(args=[
        "--use-fake-device-for-media-stream", "--use-fake-ui-for-media-stream",
        "--autoplay-policy=no-user-gesture-required",
    ])
    for drive in (False, True):
        left = browser.new_page(viewport={"width": 360, "height": 760})
        right = browser.new_page()
        if drive:
            right.add_init_script("window.received=[];window.webkit={messageHandlers:{robart:{postMessage:m=>received.push(m)}}}")
        for tab in (left, right):
            tab.set_default_timeout(18000)
            tab.goto(page + ("" if drive else "?call"))
            assert tab.evaluate("document.documentElement.scrollWidth <= innerWidth")
        if drive:
            for tab in (left, right):
                tab.check("#media")
        else:
            left.click("#start")
            right.click("#receive")
            assert not right.is_visible("#pilot")
        right.fill("#input", "mã sai")
        right.click("#apply")
        assert "Kiểm tra mã" in right.inner_text("#state")
        left.click("#pair")
        for src, dst in [(left, right), (right, left)]:
            src.wait_for_function("document.querySelector('#out').value.length>0")
            dst.fill("#input", src.input_value("#out"))
            dst.click("#apply")
        for tab in (left, right):
            tab.wait_for_function("link?.readyState==='open' && document.querySelector('#remote').srcObject?.getAudioTracks().some(t=>!t.muted)")
            if tab is right or not drive:
                tab.wait_for_function("document.querySelector('#remote').videoWidth>0")
            tab.click("#mute")
            assert tab.evaluate("!stream.getAudioTracks()[0].enabled")
        if drive:
            assert right.evaluate("received.includes('ready')")
        else:
            left.click("#camera")
            assert left.evaluate("!stream.getVideoTracks()[0].enabled")
        left.click("#end")
        for tab in (left, right):
            tab.wait_for_function("finished && stream.getTracks().every(t=>t.readyState==='ended')")
            tab.close()
        print("PASS: audio, video, mute and shutdown", "native bridge mock" if drive else "call")
    browser.close()

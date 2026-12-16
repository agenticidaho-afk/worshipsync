"""Maintainer smoke test for the production download after website deployment."""
from hashlib import sha256
from pathlib import Path
import shutil

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=shutil.which("google-chrome") or shutil.which("chromium"))
    page = browser.new_page(accept_downloads=True)
    page.goto("https://agenticidaho.com/projects/", wait_until="domcontentloaded")
    with page.expect_download(timeout=15000) as event:
        page.get_by_role("link", name="Download the offline HTML file", exact=True).click()
    download = event.value
    assert download.suggested_filename == "WorshipSync.html"
    data = download.path().read_bytes()
    expected = Path("WorshipSync.html").read_bytes()
    if data != expected:
        pos = next((i for i,(a,b) in enumerate(zip(data,expected)) if a!=b),min(len(data),len(expected)))
        print("Sizes and first changed byte",len(data),len(expected),pos,repr(data[pos:pos+110]))
    assert data == Path("WorshipSync.html").read_bytes(), sha256(data).hexdigest()
    print("Production download matches source", sha256(data).hexdigest())
    page.context.set_offline(True)
    target = download.path().with_suffix(".html")
    target.write_bytes(data)
    page.goto(target.as_uri())
    page.get_by_role("button", name="Run demo").click(timeout=5000)
    page.locator("#count").filter(has_text="2 / 4").wait_for(timeout=7000)
    print("Offline playback passed")
    browser.close()

"""Run with python test_desk.py using Playwright and Chromium."""
import shutil
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=shutil.which("google-chrome") or shutil.which("chromium"))
    page = browser.new_page(viewport={"width":1200,"height":960})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(Path("WorshipSync.html").resolve().as_uri())
    count = page.locator("#count")
    def send(s):
        page.fill("#heard", s)
        page.press("#heard","Enter")
    assert count.inner_text() == "1 / 4"
    send("I once was lost")
    assert count.inner_text() == "1 / 4"
    page.select_option("#mode","Assist")
    send("I once was lost")
    page.click("#accept")
    assert count.inner_text() == "2 / 4"
    page.select_option("#mode","Automatic")
    send("silence")
    assert count.inner_text() == "2 / 4"
    send("Twas grace that taught")
    assert count.inner_text() == "3 / 4"
    send("Amazing grace how sweet")
    assert count.inner_text() == "3 / 4"
    page.click("#prev")
    assert page.input_value("#mode") == "Observe"
    with page.expect_popup() as output:
        page.click("#open")
    screen = output.value
    assert "once was lost" in screen.inner_text("body")
    page.click("#blank")
    assert not screen.inner_text("body")
    page.click("#edit")
    page.fill("#lyrics","One two three\n\nOne two three\n\n<b>test hello world</b>")
    page.click("#save")
    page.click("#blank")
    page.select_option("#mode","Automatic")
    send("One two three")
    assert "No unique" in page.inner_text("#msg")
    page.click("#list button:nth-child(3)")
    assert "<b>" in screen.inner_text("body") and not screen.locator("b").count()
    screen.close()
    page.set_viewport_size({"width":360,"height":790})
    assert page.evaluate("document.body.scrollWidth<=innerWidth")
    page.click("#edit")
    page.click("#sample")
    page.click("#save")
    page.click("#demo")
    page.wait_for_timeout(3400)
    assert count.inner_text()=="2 / 4"
    page.press("body","Escape")
    assert page.input_value("#mode")=="Observe"
    assert not errors,errors
    browser.close()
    print("Browser checks passed")


from playwright.sync_api import sync_playwright
from datetime import datetime, timedelta

def test_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        context = browser.new_context()
        page = context.new_page()

        page.goto("http://portal-qa.cr.zindagi.tech/login")

        page.get_by_label("user Name or Email").fill("stageuser@zindagi.corp")

        page.get_by_role("textbox", name="Password").fill("Stage@1234")

        page.get_by_role("button", name="Login").click()

        input("press enter to exit")


        page.wait_for_load_state("networkidle")

        print("login success")

        browser.close()

test_login()
from playwright.sync_api import sync_playwright, expect
from datetime import datetime, timedelta


def launch_game_flow():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=200)
        context = browser.new_context()
        page = context.new_page()

        # ================= LOGIN =================
        page.goto("http://portal-qa.cr.zindagi.tech/login")

        page.get_by_label("User Name or Email").fill("stageuser@zindagi.corp")
        page.get_by_role("textbox", name="Password").fill("Stage@1234")
        page.get_by_role("button", name="LOGIN").click()

        page.get_by_text("CYBER EXERCISE").wait_for()
        page.get_by_role("button", name="CYBER EXERCISE").click()

        # ================= CREATE GAME =================
        page.get_by_role("button", name="Create").wait_for()
        page.get_by_role("button", name="Create").click()

        # =================================================
        # STEP 1: BASIC GAME DETAILS
        # =================================================
        page.get_by_label("Basic Information")

        page.get_by_label("Game Name").click()
        page.get_by_label("Game Name").fill("Automation-4")

        page.get_by_label("Description").click()
        page.get_by_label("Description").fill("New Game")

        page.get_by_text("Select Template JSON", exact=False).click()

        page.locator(
            "div[role='gridcell'][col-id='templateName']",
            has_text="DoNotDelete2"
        ).click()

        page.get_by_text("Save and Continue", exact=True).click()

        # ================= CONFIRM POPUP =================
        yes_btn = page.locator(
            "button",
            has=page.locator("p", has_text="Yes")
        )

        yes_btn.wait_for(state="visible", timeout=20000)
        expect(yes_btn).to_be_enabled(timeout=20000)
        yes_btn.click()

        # =================================================
        # STEP 2: DATE & TIME
        # =================================================
        page.get_by_text("SYSTEM INFORMATION").wait_for()

        total_phases_input = page.locator(
            "input[name='totalPhases'][placeholder='Enter Total Phases']"
        )

        total_phases_input.wait_for(state="visible", timeout=20000)
        total_phases_input.clear()
        total_phases_input.fill("1")

        page.locator(
            "span[aria-label='Please Enter Event Timings']"
        ).wait_for()

        #------------------------------------------------------------------------

        now = datetime.now()

        event_start = now + timedelta(minutes=30)
        event_end = now + timedelta(hours=6)

        page.get_by_label("Start date and time").fill(event_start.strftime("%d/%m/%Y"))
        page.keyboard.press("Tab")

        page.get_by_label("Start date and time").nth(0).click()
        page.keyboard.type(event_start.strftime("%I:%M %p"), delay=40)
        page.keyboard.press("Enter")

        page.get_by_label("End date and time").fill(event_end.strftime("%d/%m/%Y"))
        page.keyboard.press("Tab")

        page.get_by_label("End date and time").nth(0).click()
        page.keyboard.type(event_end.strftime("%I:%M %p"), delay=40)
        page.keyboard.press("Enter")

        page.get_by_text("Please Select Active Timings", exact=False).wait_for()

        active_start = now + timedelta(minutes=45)
        active_end = event_end - timedelta(minutes=45)

        page.get_by_label("Start Time").nth(1).click()
        page.keyboard.type(active_start.strftime("%I:%M %p"), delay=40)
        page.keyboard.press("Enter")

        page.get_by_label("End Time").nth(1).click()
        page.keyboard.type(active_end.strftime("%I:%M %p"), delay=40)
        page.keyboard.press("Enter")



        page.get_by_role("button", name="Save & Continue").click()

        # =================================================
        # STEP 3: PARTICIPANTS / CONFIG
        # =================================================
        page.get_by_text("Participants", exact=False).wait_for()


launch_game_flow()
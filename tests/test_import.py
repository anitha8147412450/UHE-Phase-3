import time

import pytest
from playwright.sync_api import sync_playwright

from pages.lead_page import LeadsPage
from pages.login_page import LoginPage

@pytest.mark.smoke
def test_import_lead():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        login = LoginPage(page)
        leads = LeadsPage(page)

        # Login
        login.navigate()
        login.login("anitha555@yopmail.com", "Aezion@720")

        print("Logged in success")

        # Navigate to Leads
        leads.go_to_leads()

        print("Add lead page opened")


        leads.click_import()
        print.info("Clicked on the 'Import' button")
        time.sleep(2)

        # Locator for the file input (adjust if needed, e.g., by name or class)
        file_input_locator = "input#File"  # or "input[name='File']"

        # Upload test_data.xlsx
        leads.excel_upload(file_input_locator)
        print.info("test_data.xlsx uploaded successfully")
        time.sleep(2)

        leads.click_save_import()

        # Optional: Wait for success toast / message
        success_message_locator = "Imported successfully"
        print.validate_toaster_message(success_message_locator)
        print.info(f"______________________ Leads Import - COMPLETED  ________________________")
        print(f"Leads Import completed ")


        browser.close()

import time
import random
import os
from playwright.sync_api import expect, Page

from faker import Faker
from pathlib import Path

class LeadsPage:
    def __init__(self, page):
        self.page = page
        # self.form = page.locator('#AddOrUpdateLeadForm')
        # self.firstname=self.form.locator()

    def go_to_leads(self):
        self.page.locator("#LeadsMenu").click()

    def click_add_lead(self):
        self.page.get_by_role("main").get_by_role("link", name="Add Lead").click()

    def fill_lead_form(self):
        self.faker = Faker()
        self.page.get_by_role("button", name="Save").first.click()
        print("Please enter the mandatory fields")
        time.sleep(3)
        first_name=self.faker.first_name()
        self.page.locator("#FirstName").fill(first_name)
        last_name=self.faker.last_name()
        self.page.locator("#LastName").fill(last_name)
        lead_name=f"{first_name} {last_name}" 
        email=self.faker.email()
        self.page.locator("#Email").fill(email)
        self.page.locator("#Address1").fill("Bamgalore")
        self.page.locator("#Zip").fill("04045")
        return lead_name

    def select_dropdowns(self):
        # Example dropdown selections from your script
        self.page.get_by_role("combobox", name="Select").nth(1).click()
        self.page.locator("#bs-select-25-4").click()

        self.page.get_by_role("combobox", name="Select").nth(1).click()
        self.page.locator("#bs-select-26-1").click()

        self.page.locator("#LongLeadSource-drop").get_by_role("combobox", name="Select").click()
        self.page.locator("#bs-select-27-1").click()

    def save_lead(self):
        self.page.get_by_role("button", name="Save").first.click()

    def open_created_lead(self, lead_name):
        self.page.get_by_role("link", name=lead_name).click(timeout=30000)
        time.sleep(5)
    def validate_lead_name_visible(self, lead_name):
        time.sleep(2)
        expect(self.page.locator("h4.text-dark")).to_have_text(lambda text: lead_name in text)

    def validate_toaster_message(self, expected_message):
        toaster = self.page.locator('#toast-container .toast-message')
        # toaster.wait_for(state='visible', timeout=5000)  # Adjust timeout as needed
        actual_message = toaster.inner_text().strip()
        assert actual_message == expected_message, f"Expected '{expected_message}' but got '{actual_message}'"
        print(f"Toaster message validated: {actual_message}")

    def click_save_import(self):
        self.page.locator("#btnLeadsImport").click(timeout=30000)
        time.sleep(4) 

    # @staticmethod
    def excel_upload(self, locator):
        excel_folder = Path(r"C:\Users\AnithaKN\Documents\UHE_Phase_3_Automation\data_files")
        # List all .xlsx and .xls files in the folder
        excel_files = [
            f for f in os.listdir(excel_folder)
            if f.lower().endswith(('.xlsx', '.xls'))
        ]

        if not excel_files:
            print.error(f"No Excel files found in {excel_folder}")
            raise FileNotFoundError(f"No Excel files found in {excel_folder}")

        # Limit to 1 file (or available if less)
        number_of_files = min(1, len(excel_files))
        selected_files = random.sample(excel_files, number_of_files)

        # Create absolute file paths
        file_paths = [excel_folder / file_name for file_name in selected_files]

        # Upload the file(s)
        self.page.locator(locator).set_input_files(file_paths)

        print(f'Excel file uploaded successfully: {file_paths}')
            
    def click_import(self):
        # Using visible link text
        import_btn = self.page.locator("a.btn.btn-success", has_text="Import")
        import_btn.click()

    def verify_generated_name_in_table(self,full_name):
        time.sleep(8)
        # Wait until the element with id="divLeadsList" is visible
        self.page.wait_for_selector("#divLeadsList", state="visible", timeout=10000)  # 10s timeout
        table_row_locator = self.page.locator('tr')
        # full_name = f"{first_name} {last_name}"
        name_locator = table_row_locator.locator(f'a:text("{full_name}")')
        is_visible = name_locator.is_visible()
        if is_visible:
            print(f"\nName {full_name} is visible in the table.")
        else:
            print(f"Name {full_name} is NOT visible in the table.")
        assert is_visible, f"Name {full_name} not found in the leads table."
        

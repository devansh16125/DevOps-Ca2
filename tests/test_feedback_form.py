"""
tests/test_feedback_form.py
Sub Task 4 – Selenium test cases for Student Feedback Registration Form
Run: python -m pytest tests/ -v
"""

import time
import os
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

# ── Helpers ────────────────────────────────────────────────────────────────────
BASE_DIR  = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FORM_URL  = f"file:///{BASE_DIR}/index.html".replace("\\", "/")
WAIT_SEC  = 5


def get_driver():
    options = Options()
    options.add_argument("--headless")          # run without opening a window
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1280,900")
    return webdriver.Chrome(options=options)


def fill_valid_form(driver):
    """Helper: fill all fields with valid data."""
    driver.find_element(By.ID, "studentName").send_keys("John Doe")
    driver.find_element(By.ID, "email").send_keys("john.doe@example.com")
    driver.find_element(By.ID, "mobile").send_keys("9876543210")
    Select(driver.find_element(By.ID, "department")).select_by_value("CS")
    driver.find_element(By.CSS_SELECTOR, "input[name='gender'][value='Male']").click()
    driver.find_element(By.ID, "feedback").send_keys(
        "The course content was well structured and very informative. "
        "I really enjoyed the practical sessions."
    )


# ── Fixtures ───────────────────────────────────────────────────────────────────
@pytest.fixture(scope="function")
def driver():
    d = get_driver()
    yield d
    d.quit()


# ── Test Cases ─────────────────────────────────────────────────────────────────

class TestFeedbackForm:

    # TC-01: Page opens successfully
    def test_01_page_opens(self, driver):
        driver.get(FORM_URL)
        assert "Student Feedback" in driver.title or \
               "Student Feedback" in driver.find_element(By.TAG_NAME, "h1").text, \
               "Page did not load correctly"

    # TC-02: Valid data → successful submission (success banner visible)
    def test_02_valid_submission(self, driver):
        driver.get(FORM_URL)
        fill_valid_form(driver)
        driver.find_element(By.ID, "submitBtn").click()
        wait = WebDriverWait(driver, WAIT_SEC)
        banner = wait.until(EC.visibility_of_element_located((By.ID, "successBanner")))
        assert banner.is_displayed(), "Success banner should appear on valid submission"

    # TC-03: Blank form → all required error messages shown
    def test_03_blank_form_errors(self, driver):
        driver.get(FORM_URL)
        driver.find_element(By.ID, "submitBtn").click()
        time.sleep(0.5)

        errors = {
            "nameError":       "Student name error missing",
            "emailError":      "Email error missing",
            "mobileError":     "Mobile error missing",
            "departmentError": "Department error missing",
            "genderError":     "Gender error missing",
            "feedbackError":   "Feedback error missing",
        }
        for error_id, message in errors.items():
            elem = driver.find_element(By.ID, error_id)
            assert "show" in elem.get_attribute("class"), message

    # TC-04: Invalid email format → email error shown
    def test_04_invalid_email(self, driver):
        driver.get(FORM_URL)
        driver.find_element(By.ID, "studentName").send_keys("Jane Smith")
        driver.find_element(By.ID, "email").send_keys("not-an-email")
        driver.find_element(By.ID, "mobile").send_keys("9000000000")
        Select(driver.find_element(By.ID, "department")).select_by_value("IT")
        driver.find_element(By.CSS_SELECTOR, "input[name='gender'][value='Female']").click()
        driver.find_element(By.ID, "feedback").send_keys(
            "This is a feedback comment with more than ten words here."
        )
        driver.find_element(By.ID, "submitBtn").click()
        time.sleep(0.5)

        email_error = driver.find_element(By.ID, "emailError")
        assert "show" in email_error.get_attribute("class"), \
            "Email error should appear for invalid format"

    # TC-05: Invalid mobile number → mobile error shown
    def test_05_invalid_mobile(self, driver):
        driver.get(FORM_URL)
        driver.find_element(By.ID, "studentName").send_keys("Alex Kumar")
        driver.find_element(By.ID, "email").send_keys("alex@example.com")
        driver.find_element(By.ID, "mobile").send_keys("12345abc")   # invalid
        Select(driver.find_element(By.ID, "department")).select_by_value("EC")
        driver.find_element(By.CSS_SELECTOR, "input[name='gender'][value='Other']").click()
        driver.find_element(By.ID, "feedback").send_keys(
            "Feedback with more than ten words to pass the minimum word count validation."
        )
        driver.find_element(By.ID, "submitBtn").click()
        time.sleep(0.5)

        mobile_error = driver.find_element(By.ID, "mobileError")
        assert "show" in mobile_error.get_attribute("class"), \
            "Mobile error should appear for invalid number"

    # TC-06: Department dropdown works correctly
    def test_06_dropdown_selection(self, driver):
        driver.get(FORM_URL)
        dept_select = Select(driver.find_element(By.ID, "department"))
        dept_select.select_by_value("ME")
        assert dept_select.first_selected_option.get_attribute("value") == "ME", \
            "Department dropdown did not select the expected option"

    # TC-07: Submit button submits the form (triggers validation)
    def test_07_submit_button_works(self, driver):
        driver.get(FORM_URL)
        submit_btn = driver.find_element(By.ID, "submitBtn")
        assert submit_btn.is_displayed() and submit_btn.is_enabled(), \
            "Submit button should be visible and enabled"
        submit_btn.click()
        time.sleep(0.5)
        # At least one error should appear (blank form)
        name_error = driver.find_element(By.ID, "nameError")
        assert "show" in name_error.get_attribute("class"), \
            "Submit button click should trigger validation"

    # TC-08: Reset button clears all fields
    def test_08_reset_button_works(self, driver):
        driver.get(FORM_URL)
        fill_valid_form(driver)
        driver.find_element(By.ID, "resetBtn").click()
        time.sleep(0.3)

        assert driver.find_element(By.ID, "studentName").get_attribute("value") == "", \
            "Name field should be cleared after reset"
        assert driver.find_element(By.ID, "email").get_attribute("value") == "", \
            "Email field should be cleared after reset"
        assert driver.find_element(By.ID, "feedback").get_attribute("value") == "", \
            "Feedback field should be cleared after reset"

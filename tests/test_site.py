import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

BASE_URL = os.getenv("BASE_URL", "http://web")
OUTPUT_DIR = os.getenv("OUTPUT_DIR", "/output")
ROLL = "FA23-BSE-072"


@pytest.fixture
def driver():
    opts = Options()
    opts.binary_location = "/usr/bin/chromium"
    for arg in ["--headless=new", "--no-sandbox", "--disable-dev-shm-usage", "--window-size=1280,800"]:
        opts.add_argument(arg)
    drv = webdriver.Chrome(service=Service("/usr/bin/chromedriver"), options=opts)
    drv.get(BASE_URL)
    yield drv
    drv.quit()


def test_title_contains_roll_number(driver):
    assert ROLL in driver.title


def test_heading(driver):
    assert driver.find_element(By.ID, "heading").text == "CI/CD Pipeline Assignment"


def test_button_click_shows_message(driver):
    driver.find_element(By.ID, "message-btn").click()
    assert driver.find_element(By.ID, "message").text == "Hello! The button works."


def test_text_input_submit(driver):
    driver.find_element(By.ID, "text-input").send_keys("Selenium rocks")
    driver.find_element(By.ID, "submit-btn").click()
    assert driver.find_element(By.ID, "output").text == "You entered: Selenium rocks"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    driver.save_screenshot(os.path.join(OUTPUT_DIR, "screenshot.png"))

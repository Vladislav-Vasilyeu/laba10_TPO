import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.options import Options

BASE_URL = "http://127.0.0.1:5500/index.html"

@pytest.fixture(scope="module")
def driver():
    options = Options()
    options.add_argument("-headless")
    options.add_argument("--width=1280")
    options.add_argument("--height=800")
    drv = webdriver.Firefox(options=options)
    drv.implicitly_wait(5)
    yield drv
    drv.quit()

def test_page_loads(driver):
    driver.get(BASE_URL)
    assert driver.title == "Форма регистрации"
    assert driver.find_element(By.TAG_NAME, "h2").text == "Регистрация"

def test_all_form_fields_present(driver):
    driver.get(BASE_URL)
    for field_id in ["name", "email", "password", "city", "message"]:
        assert driver.find_element(By.ID, field_id).is_displayed()

def test_fill_form_fields(driver):
    driver.get(BASE_URL)
    driver.find_element(By.ID, "name").send_keys("Иван")
    driver.find_element(By.ID, "email").send_keys("ivan@example.com")
    driver.find_element(By.ID, "password").send_keys("secret123")
    assert driver.find_element(By.ID, "name").get_attribute("value") == "Иван"
    assert driver.find_element(By.ID, "email").get_attribute("value") == "ivan@example.com"
    assert driver.find_element(By.ID, "password").get_attribute("value") == "secret123"

def test_city_select_and_submit_button(driver):
    driver.get(BASE_URL)

    select = driver.find_element(By.ID, "city")
    options = [o.text for o in select.find_elements(By.TAG_NAME, "option")]
    assert "Минск" in options
    assert "Брест" in options

    btn = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
    assert btn.is_displayed()
    assert btn.text == "Отправить"
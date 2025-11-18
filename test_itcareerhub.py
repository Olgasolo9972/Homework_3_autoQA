import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://itcareerhub.de/ru")
    yield driver
    driver.quit()


# Закрытие баннера с куки
def close_cookie_banner(driver):
    try:
        cookie_btn = WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".cc-btn"))
        )
        cookie_btn.click()
    except:
        pass


# Универсальная проверка ссылки
def wait_for_link(driver, text):
    return WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.XPATH, f"//a[.//span[text()='{text}']]")
        )
    )


# 1. Логотип
def test_logo_displayed(driver):
    close_cookie_banner(driver)
    logo = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "img[alt='IT Career Hub']"))
    )
    assert logo.is_displayed(), "Логотип не отображается"


# 2. Ссылка “Программы”
def test_link_programs(driver):
    close_cookie_banner(driver)
    link = wait_for_link(driver, "Программы")
    assert link.is_displayed(), "Ссылка 'Программы' не отображается"


# 3. Ссылка “Способы оплаты”
def test_link_payment(driver):
    close_cookie_banner(driver)
    link = wait_for_link(driver, "Способы оплаты")
    assert link.is_displayed(), "Ссылка 'Способы оплаты' не отображается"


# 4. Ссылка “Новости” - такой ссылки нет, поэтому и теста нет


# 5. Ссылка “О нас”
def test_link_about(driver):
    close_cookie_banner(driver)
    link = wait_for_link(driver, "О нас")
    assert link.is_displayed(), "Ссылка 'О нас' не отображается"


# 6. Ссылка “Отзывы”
def test_link_reviews(driver):
    close_cookie_banner(driver)
    link = wait_for_link(driver, "Отзывы")
    assert link.is_displayed(), "Ссылка 'Отзывы' не отображается"


# 7. Кнопки переключения языка
def test_language_buttons(driver):
    close_cookie_banner(driver)

    ru_button = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//a[normalize-space()='ru']"))
    )
    de_button = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//a[normalize-space()='de']"))
    )

    assert ru_button.is_displayed(), "Кнопка 'ru' не отображается"
    assert de_button.is_displayed(), "Кнопка 'de' не отображается"



# 8. Иконка телефона + текст
def test_phone_icon_text(driver):
    close_cookie_banner(driver)

    # Переход на страницу контактов
    driver.get("https://itcareerhub.de/ru/contact-us")

    # Ждём появления иконки телефона (SVG)
    phone_icon = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, 'img[src*="Group_3800.svg"]')
        )
    )

    phone_icon.click()

    expected_text = "Если вы не дозвонились, заполните форму на сайте. Мы свяжемся с вами"

    # Ждём появления текста
    text_element = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.XPATH, f"//*[contains(text(), '{expected_text}')]")
        )
    )

    assert text_element.is_displayed(), "Текст после клика на телефонную иконку не отображается"

from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from page_locators.locators import Locators

class TestLogout:
    def test_user_logout(self, driver):
    # Инициализация драйвера (например, Chrome)
        driver = webdriver.Chrome()
    
    # Открытие стартовой страницы и авторизация пользователя
        driver.get(locators.main_page_url)  # Замените на URL вашего приложения
    
    # Авторизоваться под заранее созданным пользователем
        email_input = driver.find_element(*locators.EMAIL_FIELD)  
        password_input = driver.find_element(*locators.PASSWORD_FIELD)  
        email_input.send_keys(UserData.correct_email)
        password_input.send_keys(UserData.password)
    
    
    # Нажать кнопку "Выйти"
        btn_logout = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(locators.LOGUT_BUTTON))
        btn_logout.click()
    

    # Проверить отображение кнопки "Вход и регистрация"
        btn_login_registration = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(locators.LOGIN_REGISTRATION_BUTTON))
        assert btn_login_registration.is_displayed()
    


from selenium import webdriver
from src.data import UserData
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from locators.registration_page_locators import RegistrationPageLocators

class TestLogout:
    def test_user_logout(self, driver):
    
        driver = webdriver.Chrome()
    
        # Открытие стартовой страницы и авторизация пользователя
        driver.get(RegistrationPageLocators.main_page_url)  
    
        # Авторизоваться под заранее созданным пользователем
        email_input = driver.find_element(*RegistrationPageLocators.EMAIL_FIELD)  
        password_input = driver.find_element(*RegistrationPageLocators.PASSWORD_FIELD)  
        email_input.send_keys(UserData.correct_email)
        password_input.send_keys(UserData.password)
    
    
        # Нажать кнопку "Выйти"
        btn_logout = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(RegistrationPageLocators.LOGUT_BUTTON))
        btn_logout.click()
    

        # Проверить отображение кнопки "Вход и регистрация"
        btn_login_registration = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(RegistrationPageLocators.LOGIN_REGISTRATION_BUTTON))
        assert btn_login_registration.is_displayed()
    


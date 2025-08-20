from selenium import webdriver
from src.data import UserData
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from locators.registration_page_locators import RegistrationPageLocators

class TestLogin:
    def test_user_login(self, driver):
    # Инициализация драйвера (например, Chrome)
        driver = webdriver.Chrome()
    
    # Открытие стартовой страницы
        driver.get(RegistrationPageLocators.main_page_url)  # Замените на URL вашего приложения
    
    # Нажать кнопку "Вход и регистрация"
        btn_login_registration = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(RegistrationPageLocators.LOGIN_REGISTRATION_BUTTON))
        btn_login_registration.click()
    
    # Заполнить поля формы авторизации
        email_input = driver.find_element(*RegistrationPageLocators.EMAIL_FIELD)  
        password_input = driver.find_element(*RegistrationPageLocators.PASSWORD_FIELD)  
        email_input.send_keys(UserData.correct_email)
        password_input.send_keys(UserData.password)
       
    
    # Нажать кнопку "Войти"
        btn_login = driver.find_element(*RegistrationPageLocators.LOGIN_BUTTON)  # Замените ID
        btn_login.click()
    
    # Проверка перехода на главную страницу
        WebDriverWait(driver, 10).until(EC.url_contains(RegistrationPageLocators.main_page_url))
    
    # Проверить отображение имени пользователя и аватара
        assert WebDriverWait(driver, 10).until(EC.presence_of_element_located(RegistrationPageLocators.USER_AVATAR)).is_displayed()
        assert driver.find_element(*RegistrationPageLocators.USER_NAME).text == "User"
      
    


from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from src.data import UserData
from locators.registration_page_locators import RegistrationPageLocators
from faker import Faker

class TestRegistration:
    def test_user_registration(self, driver):
    # Инициализация драйвера 
        driver = webdriver.Chrome()
    
    # Открытие стартовой страницы
        driver.get(RegistrationPageLocators.main_page_url)  
    
    # Нажать кнопку "Вход и регистрация"
        btn_login_registration = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(RegistrationPageLocators.LOGIN_REGISTRATION_BUTTON))
        btn_login_registration.click()
    
    # Нажать кнопку "Нет аккаунта"
        btn_no_account = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(RegistrationPageLocators.NO_ACCOUNT_BUTTON))
        btn_no_account.click()
    
    # Заполнить форму регистрации
        email_input = driver.find_element(*RegistrationPageLocators.EMAIL_FIELD)  
        password_input = driver.find_element(*RegistrationPageLocators.PASSWORD_FIELD) 
        confirm_password_input = driver.find_element(*RegistrationPageLocators.CONFIRM_PASSWORD_FIELD)  
    
        email_input.send_keys(Faker.email())
        password_input.send_keys(UserData.password)
        confirm_password_input.send_keys(UserData.password)
    
    # Нажать кнопку "Создать аккаунт"
        btn_create_account = driver.find_element(*RegistrationPageLocators.CREATE_ACCOUNT_BUTTON)  
        btn_create_account.click()
    
    # Проверка перехода на главную страницу
        WebDriverWait(driver, 10).until(EC.url_contains(RegistrationPageLocators.main_page_url))
    
    # Проверить отображение имени пользователя и аватара
        assert WebDriverWait(driver, 10).until(EC.presence_of_element_located(RegistrationPageLocators.USER_AVATAR)).is_displayed()
        assert driver.find_element(*RegistrationPageLocators.USER_NAME).text == "User"
        
     
    

    def test_registration_with_incorrect_email(self, driver):
    # Инициализация драйвера (например, Chrome)
        driver = webdriver.Chrome()
    
    # Открытие стартовой страницы
        driver.get(RegistrationPageLocators.main_page_url)  # Замените на URL вашего приложения
    
    # Нажать кнопку "Вход и регистрация"
        btn_login_registration = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(RegistrationPageLocators.LOGIN_REGISTRATION_BUTTON))
        btn_login_registration.click()
    
    # Нажать кнопку "Нет аккаунта"
        btn_no_account = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(RegistrationPageLocators.NO_ACCOUNT_BUTTON))
        btn_no_account.click()
    
    # Заполнить поле Email некорректным значением
        email_input = driver.find_element(*RegistrationPageLocators.EMAIL_FIELD)  
        email_input.send_keys(UserData.not_correct_email)
        password_input = driver.find_element(*RegistrationPageLocators.PASSWORD_FIELD)  
        confirm_password_input = driver.find_element(*RegistrationPageLocators.CONFIRM_PASSWORD_FIELD)
        password_input.send_keys(UserData.password)
        confirm_password_input.send_keys(UserData.password)
    
    # Нажать кнопку "Создать аккаунт"
        btn_create_account = driver.find_element(*RegistrationPageLocators.CREATE_ACCOUNT_BUTTON)  
        btn_create_account.click()
    
    # Проверка отображения ошибки под полем Email
        error_message = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(RegistrationPageLocators.EMAIL_ERROR_MESSAGE)  
    )
        assert "Ошибка" in error_message.text
    
    # Проверка выделения полей красным
        email_field = driver.find_element(*RegistrationPageLocators.RED_EMAIL_FIELD)
        password_field = driver.find_element(*RegistrationPageLocators.RED_PASSWORD_FIELD)  
        repeat_password_field = driver.find_element(*RegistrationPageLocators.RED_SUBMIT_PASSWORD_FIELD)  
    
        assert email_field.value_of_css_property("border-color") == "#ff6969"
        assert password_field.value_of_css_property("border-color") == "#ff6969"
        assert repeat_password_field.value_of_css_property("border-color") == "#ff6969"
    

    def test_registration_with_existing_email(self, driver):
        # Инициализация драйвера (например, Chrome)
        driver = webdriver.Chrome()
    
        # Открытие стартовой страницы
        driver.get(RegistrationPageLocators.main_page_url)   # Замените на URL вашего приложения
    
        # Нажать кнопку "Вход и регистрация"
        btn_login_registration = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(RegistrationPageLocators.LOGIN_REGISTRATION_BUTTON))
        btn_login_registration.click()
    
    
        # Нажать кнопку "Нет аккаунта"
        btn_no_account = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(RegistrationPageLocators.NO_ACCOUNT_BUTTON))
        btn_no_account.click()
    
        # Заполнить поля формы регистрации данными уже существующего пользователя
        email_input = driver.find_element(*RegistrationPageLocators.EMAIL_FIELD)  
        password_input = driver.find_element(*RegistrationPageLocators.PASSWORD_FIELD)  
        confirm_password_input = driver.find_element(*RegistrationPageLocators.CONFIRM_PASSWORD_FIELD)  
    
        email_input.send_keys(UserData.correct_email)
        password_input.send_keys(UserData.password)
        confirm_password_input.send_keys(UserData.password)
    
        # Нажать кнопку "Создать аккаунт"
        btn_create_account = driver.find_element(*RegistrationPageLocators.CREATE_ACCOUNT_BUTTON)  
        btn_create_account.click()
    
    
        # Проверка отображения ошибки под полем Email
        error_message = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(RegistrationPageLocators.EMAIL_ERROR_MESSAGE))
        assert "Ошибка" in error_message.text
    
        # Проверка выделения полей красным
        email_field = driver.find_element(*RegistrationPageLocators.RED_EMAIL_FIELD)
        password_field = driver.find_element(*RegistrationPageLocators.RED_PASSWORD_FIELD)  
        repeat_password_field = driver.find_element(*RegistrationPageLocators.RED_SUBMIT_PASSWORD_FIELD)  
    
        assert email_field.value_of_css_property("border-color") == "#ff6969"
        assert password_field.value_of_css_property("border-color") == "#ff6969"
        assert repeat_password_field.value_of_css_property("border-color") == "#ff6969"
 
  

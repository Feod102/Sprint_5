from selenium import webdriver
from src.data import UserData
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from locators.registration_page_locators import RegistrationPageLocators

class TestCreateAd:
    def test_create_ad_unauthorized(self, driver):

        driver = webdriver.Chrome()
    
        # Открытие стартовой страницы
        driver.get(RegistrationPageLocators.main_page_url)  
    
        # Нажать кнопку "Разместить объявление"
        btn_post_ad = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(RegistrationPageLocators.POST_AN_AD_BUTTON))
        btn_post_ad.click()
    
        # Проверка отображения модального окна с сообщением
        modal_header = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(RegistrationPageLocators.MODAL_WINDOW_WITH_MESSAGE))
        assert "Чтобы разместить объявление, авторизуйтесь" in modal_header.text
    

    def test_create_authorized(self, driver):
        """7.Создание объявления авторизованным пользователем"""

        driver.get(RegistrationPageLocators.main_page_url)

        #  Нажать кнопку «Вход и регистрация».
        btn_login_registration = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(RegistrationPageLocators.LOGIN_REGISTRATION_BUTTON))
        btn_login_registration.click()

        # 2. Заполнить все поля формы авторизации и нажать кнопку «Войти».
        email_input = driver.find_element(*RegistrationPageLocators.EMAIL_FIELD)  
        password_input = driver.find_element(*RegistrationPageLocators.PASSWORD_FIELD)  
        email_input.send_keys(UserData.correct_email)
        password_input.send_keys(UserData.password)
        btn_login = driver.find_element(*RegistrationPageLocators.LOGIN_BUTTON)
        btn_login.click()

        # 3. Нажать кнопку «Разместить объявление».
        btn_post_ad = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(RegistrationPageLocators.POST_AN_AD_BUTTON))
        btn_post_ad.click()

        # 4. Заполнить все поля формы: «Название», «Описание товара», «Стоимость» — стоимость должна быть указана в числовом формате.
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationPageLocators.PRODUCT_NAME)).send_keys(UserData.name_product)
        driver.find_element(*RegistrationPageLocators.PRODUCT_DESCRIPTION).send_keys(UserData.description)
        driver.find_element(*RegistrationPageLocators.PRODUCT_PRICE).send_keys(UserData.price)

        # 5. Выбрать из Dropdown «Категорию» и «Город».
        driver.find_element(*RegistrationPageLocators.DROPDOWN_CATEGORIES).click()
        driver.find_element(*RegistrationPageLocators.SELECT_CATEGORY).click()
        driver.find_element(*RegistrationPageLocators.DROPDOWN_CITY).click()
        driver.find_element(*RegistrationPageLocators.SELECT_CITY).click()

        # 6. Выбрать RabioButton «Состояние товара».
        driver.find_element(*RegistrationPageLocators.PRODUCT_STATUS_USED).click()

        # 7. Нажать кнопку «Опубликовать».
        driver.find_element(*RegistrationPageLocators.PUBLISH_BUTTON).click()

        # 8. Скролл вверх и переход в профиль пользователя.
        driver.execute_script("window.scrollTo(0, 0);", RegistrationPageLocators.USER_AVATAR)
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationPageLocators.USER_AVATAR)).click
        driver.execute_script("window.scrollTo(0, 0);", RegistrationPageLocators.bmw_ad)
        
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationPageLocators.bmw_ad)).text == UserData.name_product
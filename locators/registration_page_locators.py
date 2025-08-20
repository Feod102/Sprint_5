from selenium.webdriver.common.by import By


class RegistrationPageLocators:
    LOGIN_REGISTRATION_BUTTON = By.XPATH, "//button[contains(text(),'Вход и регистрация')]" #кнопка «Вход и регистрация».

    NO_ACCOUNT_BUTTON = By.XPATH, "//button[contains(text(),'Нет аккаунта')]" #кнопка «Нет аккаунта»

    EMAIL_FIELD = By.NAME, "email" #поле email

    PASSWORD_FIELD = By.NAME, "password" #поле "Пароль"

    CONFIRM_PASSWORD_FIELD = By.NAME, "submitPassword" #поле "Повторите пароль"

    CREATE_ACCOUNT_BUTTON = By.XPATH, "//button[contains(text(),'Создать аккаунт')]" #кнопка 'Создать аккаунт'

    USER_AVATAR = By.XPATH, "//button[@class='circleSmall']" #аватар пользователя

    USER_NAME = By.XPATH, "//h3[@class='profileText name']" #имя пользователя

    LOGIN_BUTTON = By.XPATH, "//button[contains(text()='Войти']" #кнопка «Войти»

    RED_EMAIL_FIELD = By.XPATH, "//div[contains(@class, 'input_inputError')]//input[@name='email']"

    EMAIL_ERROR_MESSAGE = By.XPATH, "//span[text()='Ошибка']" #сообщение об ошибке

    RED_PASSWORD_FIELD = By.XPATH, "//div[contains(@class, 'input_inputError')]//input[@name='password']" #поле пароль подсвечено красным

    RED_SUBMIT_PASSWORD_FIELD = By.XPATH, "//div[contains(@class, 'input_inputError')]//input[@name='submitPassword']" #поле повторите пароль подсвечено красным

    USER_AVATAR = By.XPATH, "//button[@class='circleSmall']" #аватар пользователя

    USER_NAME = By.XPATH, "//h3[@class='profileText name']" #имя пользователя

    LOGUT_BUTTON = By.XPATH, "//button[text()='Выйти']" # кнопка выйти

    POST_AN_AD_BUTTON = By.XPATH, "//button[contains(text(),'Разместить объявление')]" #кнопку «Разместить объявление».

    MODAL_WINDOW_WITH_MESSAGE = By.XPATH, "//div[contains(@class='popUp_shell')]" #модальное окно с заголовком «Чтобы разместить объявление, авторизуйтесь».

    PRODUCT_NAME = By.XPATH, "//input[contains(@class='input_inputStandart')]" #полe формы: «Название»

    PRODUCT_DESCRIPTION = By.XPATH, "//textarea[@name='description']" #«Описание товара»

    PRODUCT_PRICE = By.XPATH, "//input[@name='price']" # Стоимость

    DROPDOWN_CITY = By.XPATH, "//div[@name='city']//button[contains(@class='dropDownMenu')]" # клик город

    SELECT_CITY = By.XPATH, "//span[text()='Москва']" #выбор города

    DROPDOWN_CATEGORIES = By.XPATH, "//div[@name='category']//button[contains(@class='dropDownMenu')]" # клик категории

    SELECT_CATEGORY = By.XPATH, "//span[text()='Авто']" #выбор категории

    PRODUCT_STATUS_USED = By.XPATH, "//div[contains(@class, 'radioUnput_inputRegular')]" #RabioButton «Б/У».

    PUBLISH_BUTTON = By.XPATH, "//button[contains(text(),'Опубликовать')]" #кнопка «Опубликовать».

    my_ads = By.XPATH, "//div[@class='profilePage_listningBlock__Fi6E5']" #  в блоке «Мои объявления» 

    bmw_ad = By.XPATH, "//div[@alt='BMW']"

    main_page_url = "https://qa-desk.stand.praktikum-services.ru/"
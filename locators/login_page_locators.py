from selenium.webdriver.common.by import By

class LoginPageLocators:

    PAGE_TITLE = (By.XPATH, "//h2[contains(text(), 'Вход')]")
    EMAIL_INPUT = (By.XPATH, "//input[@name='name' and @type='text']")
    PASSWORD_INPUT = (By.XPATH, "//input[@name='Пароль' and @type='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(@class, 'button_button__33qZ0') and contains(., 'Войти')]")
    REGISTER_LINK = (By.XPATH, "//a[contains(@href, '/register') and contains(., 'Зарегистрироваться')]")
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[contains(@href, '/forgot-password') and contains(., 'Восстановить пароль')]")
    SHOW_PASSWORD_BUTTON = (By.XPATH, "//div[contains(@class, 'input__icon-action')]")
    PASSWORD_INPUT_CONTAINER_ACTIVE = (By.XPATH, '//div[contains(@class, "input_type_text") and contains(@class, "input_status_active")]')
    LOADING_MODAL = (By.XPATH, "//div[contains(@class, 'Modal_modal__P3_V5')]")

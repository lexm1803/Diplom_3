from selenium.webdriver.common.by import By

class ForgotPasswordPageLocators:

    PAGE_TITLE = (By.XPATH, "//h2[contains(text(), 'Восстановление пароля')]")
    EMAIL_INPUT = (By.XPATH, "//input[@name='name' and @type='text']")
    RESET_BUTTON = (By.XPATH, "//button[contains(@class, 'button_button__33qZ0') and contains(., 'Восстановить')]")
    LOGIN_LINK = (By.XPATH, "//a[contains(@href, '/login') and contains(., 'Войти')]")
    LOADING_MODAL = (By.XPATH, "//div[contains(@class, 'Modal_modal__P3_V5')]")

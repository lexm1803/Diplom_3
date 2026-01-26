from selenium.webdriver.common.by import By

class ResetPasswordPageLocators:

    PAGE_TITLE = (By.XPATH, "//h2[contains(text(), 'Восстановление пароля')]")
    PASSWORD_INPUT = (By.XPATH, "//div[contains(@class, 'input_type_password')]//input[@type='password']")
    CODE_INPUT = (By.XPATH, "//input[@name='name' and @type='text']") 
    SAVE_BUTTON = (By.XPATH, "//button[contains(@class, 'button_button__33qZ0') and contains(., 'Сохранить')]")
    LOADING_MODAL = (By.XPATH, "//div[contains(@class, 'Modal_modal__P3_V5')]")
    SHOW_PASSWORD_BUTTON = (By.XPATH, "//div[contains(@class, 'input__icon-action')]")
    PASSWORD_INPUT_CONTAINER_ACTIVE = (By.XPATH, '//div[contains(@class, "input_type_text") and contains(@class, "input_status_active")]')

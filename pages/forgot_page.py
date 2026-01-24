from pages.base_page import BasePage
from locators.forgot_password_page_locators import ForgotPasswordPageLocators


class ForgotPasswordPage(BasePage):

    URL = 'https://stellarburgers.education-services.ru/forgot-password'

    def open(self):
        self.open_page(self.URL)

    def wait_for_loading_to_hidden(self):
        self.wait_for_element_to_hidden(ForgotPasswordPageLocators.LOADING_MODAL)

    def is_on_forgot_password_page(self):
        return self.is_element_visible(ForgotPasswordPageLocators.PAGE_TITLE)

    def enter_email(self, email):
        self.enter_text(ForgotPasswordPageLocators.EMAIL_INPUT, email)

    def click_reset_password_button(self):
        self.click_js(ForgotPasswordPageLocators.RESET_BUTTON)

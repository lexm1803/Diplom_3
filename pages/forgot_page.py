from pages.base_page import BasePage
from locators.forgot_password_page_locators import ForgotPasswordPageLocators
from helpers.url_builder import UrlBuilder


class ForgotPasswordPage(BasePage):

    def open(self):
        self.open_page(UrlBuilder().forgot_page)

    def wait_for_loading_to_hidden(self):
        self.wait_for_element_to_hidden(ForgotPasswordPageLocators.LOADING_MODAL)

    def is_on_forgot_password_page(self):
        return self.is_element_visible(ForgotPasswordPageLocators.PAGE_TITLE)

    def enter_email(self, email):
        self.enter_text(ForgotPasswordPageLocators.EMAIL_INPUT, email)

    def click_reset_password_button(self):
        self.click_js(ForgotPasswordPageLocators.RESET_BUTTON)

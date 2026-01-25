from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators
from helpers.url_builder import UrlBuilder


class LoginPage(BasePage):

    def open(self):
        self.open_page(UrlBuilder().login_page)

    def wait_for_loading_to_hidden(self):
        self.wait_for_element_to_hidden(LoginPageLocators.LOADING_MODAL)

    def is_on_login_page(self):
        return self.is_element_visible(LoginPageLocators.PAGE_TITLE)

    def click_forgot_password_link(self):
        self.click_js(LoginPageLocators.FORGOT_PASSWORD_LINK)

    def enter_password(self, password):
        self.enter_text(LoginPageLocators.PASSWORD_INPUT, password)

    def click_show_password_button(self):
        self.click_js(LoginPageLocators.SHOW_PASSWORD_BUTTON)

    def is_password_fild_active(self):
        return self.is_element_visible(LoginPageLocators.PASSWORD_INPUT_CONTAINER_ACTIVE)

    def enter_email(self, email):
        self.enter_text(LoginPageLocators.EMAIL_INPUT, email)

    def click_login_button(self):
        self.click_js(LoginPageLocators.LOGIN_BUTTON)

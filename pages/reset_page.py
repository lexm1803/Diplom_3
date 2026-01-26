from pages.base_page import BasePage
from locators.reset_page_locators import ResetPasswordPageLocators


class ResetPasswordPage(BasePage):

    def wait_for_loading_to_hidden(self):
        self.wait_for_element_to_hidden(ResetPasswordPageLocators.LOADING_MODAL)

    def is_on_reset_password_page(self):
        return self.is_element_visible(ResetPasswordPageLocators.PAGE_TITLE)

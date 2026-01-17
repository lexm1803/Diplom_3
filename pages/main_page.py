from pages.base_page import BasePage
from locators.base_locators import BaseLocators
from locators.main_pages_locators import MainPageLocators


class MainPage(BasePage):

    def go_to_constructor(self):
        self.click(BaseLocators.HEADER_CONSTRUCTOR_LINK)

    def go_to_order_feed(self):
        self.click(BaseLocators.HEADER_ORDER_FEED_LINK)

    def go_to_profile(self):
        self.click(BaseLocators.HEADER_PROFILE_BUTTON)

    def click_first_bun(self):
        self.click(MainPageLocators.FIRST_BUN)

    def click_first_sauce(self):
        self.click(MainPageLocators.FIRST_SAUCE)

    def click_first_topping(self):
        self.click(MainPageLocators.FIRST_TOPPING)

    def get_ingredient_counter_value(self):
        return self.get_text(MainPageLocators.INGREDIENT_COUNTER)
    
    # Подумать
    def add_first_bun_to_constructor(self):
        self.drag_and_drop(MainPageLocators.FIRST_BUN, MainPageLocators.CONSTRUCTOR_AREA)

    def add_first_sauce_to_constructor(self):
        self.drag_and_drop(MainPageLocators.FIRST_SAUCE, MainPageLocators.CONSTRUCTOR_AREA)

    def add_first_topping_to_constructor(self):
        self.drag_and_drop(MainPageLocators.FIRST_TOPPING, MainPageLocators.CONSTRUCTOR_AREA)

    def click_order_button(self):
        self.click(MainPageLocators.ORDER_BUTTON)

    def is_modal_window_visible(self):
        return self.is_element_visible(MainPageLocators.MODAL_WINDOW)
    
    def close_modal_window(self):
        if self.is_modal_window_visible():
            self.click(MainPageLocators.MODAL_CLOSE_BUTTON)
        
    def open(self):
        self.open_page('https://stellarburgers.education-services.ru/')

from pages.base_page import BasePage
from locators.profile_page_locators import ProfilePageLocators
from helpers.url_builder import UrlBuilder


class ProfilePage(BasePage):

    def open(self):
        self.open_page(UrlBuilder().profile_page)

    def wait_for_loading_to_hidden(self):
        self.wait_for_element_to_hidden(ProfilePageLocators.LOADING_MODAL)

    def is_on_profile_page(self):
        return self.is_element_visible(ProfilePageLocators.PROFILE_LINK)

    def click_history_order_link(self):
        self.click_js(ProfilePageLocators.ORDER_HISTORY_LINK)

    def is_on_history_order_page(self):
        return self.is_element_visible(ProfilePageLocators.HYSTORY_ORDERS_LINK_ACTIVE)

    def get_order_list(self):
        return self.find_elements(ProfilePageLocators.ORDER_ITEM)

    def get_order_details(self, order_element):
        number = self.get_text_from_child(order_element, ProfilePageLocators.ORDER_NUMBER_REL)
        date = self.get_text_from_child(order_element, ProfilePageLocators.ORDER_DATE_REL)
        status = self.get_text_from_child(order_element, ProfilePageLocators.ORDER_STATUS_REL)
        ingredients = self.find_child_elements(order_element, ProfilePageLocators.ORDER_INGREDIENTS_REL)
        total = self.get_text_from_child(order_element, ProfilePageLocators.ORDER_TOTAL_REL)
        return {
            "number": number,
            "date": date,
            "status": status,
            "ingredients": ingredients,
            "ingredients_count": len(ingredients),
            "total": total,
        }

    def click_log_out_link(self):
        self.click_js(ProfilePageLocators.LOGOUT_BUTTON)

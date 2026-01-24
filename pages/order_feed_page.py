from pages.base_page import BasePage
from locators.order_feed_page_locators import OrderFeedPageLocators
from locators.base_locators import BaseLocators


class OrderFeedPage(BasePage):
    
    URL = 'https://stellarburgers.education-services.ru/feed'

    def open(self):
        self.open_page(self.URL)    

    def wait_for_loading_to_hidden(self):
        self.wait_for_element_to_hidden(OrderFeedPageLocators.LOADING_MODAL)

    def is_on_order_feed_page(self):
        return self.is_element_visible(OrderFeedPageLocators.PAGE_TITLE)

    def get_title(self):
        return self.get_text(OrderFeedPageLocators.PAGE_TITLE)

    def go_to_constructor(self):
        self.click_js(BaseLocators.HEADER_CONSTRUCTOR_LINK)

    def click_order_by_index(self, index):
        orders = self.get_orders_list()
        if index >= len(orders):
            raise IndexError(f'Индекс {index} выходит за пределы списка заказов {len(orders)}')
        orders_item = orders[index]
        orders_item.click()

    def get_orders_list(self):
        return self.find_elements(OrderFeedPageLocators.ORDER_ITEM)

    def get_order_details(self, order_element):
        number = self.get_text_from_child(order_element, OrderFeedPageLocators.ORDER_NUMBER_REL)
        date = self.get_text_from_child(order_element, OrderFeedPageLocators.ORDER_DATE_REL)
        status = self.get_text_from_child(order_element, OrderFeedPageLocators.ORDER_STATUS_REL)
        ingredients = self.find_child_elements(order_element, OrderFeedPageLocators.ORDER_INGREDIENTS_REL)
        total = self.get_text_from_child(order_element, OrderFeedPageLocators.ORDER_TOTAL_REL)

        return {
            "number": number,
            "date": date,
            "status": status,
            "ingredients": ingredients,
            "ingredients_count": len(ingredients),
            "total": total
        }
    
    def get_total_all_time(self):
        text = self.get_text(OrderFeedPageLocators.TOTAL_ALL_TIME)
        return int(text.replace(' ', '')) if text.isdigit() else 0

    def get_total_today(self):
        text = self.get_text(OrderFeedPageLocators.TOTAL_TODAY)
        return int(text.replace(' ', '')) if text.isdigit() else 0

    def get_progress_number(self):
        progress_number = self.wait_for_text_not_to_be(OrderFeedPageLocators.IN_PROGRESS_NUMBER, 'Все текущие заказы готовы!', timeout = 20)
        return progress_number
